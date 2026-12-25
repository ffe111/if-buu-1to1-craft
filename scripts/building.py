"""IF-BUU building on the measured 51 x 36 m grid (1 block = 1 m).

Plan frame: x = metres east of the SW corner line, z = metres south of the north
podium line, so the sheet reads north-up like the fire-escape plans. A wall drawn at
21.4 m occupies block 21. Every wall below was read off a plan photo rectified on the
column grid (columns x = 2, 14, 21, 30, 39, 48 / z = 2, 5, 14, 22, 34; 9.0 m bays).
Heights: 4.35 m per storey, rounded per floor so no level drifts more than 0.5 m.
Sources and confidence per item: docs/05-source-inventory.th.md
"""
import json
import math

OX, OY, OZ = -25, 1, -18  # plan -> world offset; street surface is world y = -1
LEVEL = {"B1": -5, "1F": 0, "2F": 4, "3F": 9, "4F": 13, "5F": 17, "6F": 22, "7F": 26, "8F": 30, "9F": 35, "10F": 39, "11F": 43, "RF": 51}
IDS = list(LEVEL)
STREET = -2

m = "minecraft:"
WHITE, GREY, DARK, BLUE = m + "white_concrete", m + "light_gray_concrete", m + "gray_concrete", m + "blue_concrete"
SLAB, TILE = m + "smooth_quartz", m + "smooth_sandstone"
WIN, MINT, NIGHT = m + "blue_stained_glass", m + "light_blue_stained_glass", m + "gray_stained_glass"
BLACK, CLEAR, METAL = m + "black_stained_glass", m + "white_stained_glass", m + "smooth_stone"
AIR, LAMP, TEAL = m + "air", m + "sea_lantern", m + "light_blue_wool"


def world(x, y, z):
    return x + OX, y + OY, z + OZ


def fill(x1, y1, z1, x2, y2, z2, block, mode=""):
    a, b, c = world(min(x1, x2), min(y1, y2), min(z1, z2))
    d, e, f = world(max(x1, x2), max(y1, y2), max(z1, z2))
    return f"fill ~{a} ~{b} ~{c} ~{d} ~{e} ~{f} {block}" + (f" {mode}" if mode else "")


def put(x, y, z, block):
    a, b, c = world(x, y, z)
    return f"setblock ~{a} ~{b} ~{c} {block}"


def sign(x, y, z, facing, *text):
    a, b, c = world(x, y, z)
    rows = [json.dumps(s.replace("'", ""), ensure_ascii=False) for s in (*text, "", "", "", "")[:4]]
    nbt = "{front_text:{messages:[" + ",".join(f"'{{\"text\":{r}}}'" for r in rows) + "]}}"
    return f"setblock ~{a} ~{b} ~{c} minecraft:oak_wall_sign[facing={facing}]{nbt}"


def label(x, y, z, text, yaw, scale):
    a, b, c = world(x, y, z)
    return (f'summon minecraft:text_display ~{a} ~{b} ~{c} {{Tags:["if_buu_label"],text:{{text:{json.dumps(text, ensure_ascii=False)},'
            f'color:"white",bold:true}},Rotation:[{yaw}f,0f],billboard:"fixed",background:0,transformation:{{left_rotation:[0f,0f,0f,1f],'
            f'right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{scale}f,{scale}f,{scale}f]}}}}')


def height(fid):
    return LEVEL[IDS[IDS.index(fid) + 1]] - LEVEL[fid]


def bow(x, start=14):
    """North face of the podium: 0 at the ends, 2 m further north in the middle."""
    return -round(2 * math.sin(math.pi * max(0.0, min(1.0, (x - start) / (51 - start)))))


def curve2f(x):
    pts = [(21, 13.7), (27.5, 9.8), (32, 8), (37, 6.3), (42, 5.3), (51, 5.2)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        if a <= x <= b:
            return int(za + (zb - za) * (x - a) / (b - a))
    return 14


def footprint(fid):
    """Slab rectangles (x1, z1, x2, z2) of each floor."""
    wing = [(0, 3, 6, 35), (7, 1, 14, 35)]
    if fid == "1F":
        return [(0, 1, 22, 35), (23, 9, 45, 35), (46, 12, 50, 35)]
    if fid == "2F":
        return [(0, 1, 14, 35), (15, 14, 20, 35)] + [(x, curve2f(x), x, 35) for x in range(21, 51)]
    if fid in ("3F", "4F"):
        return wing + [(15, 2, 17, 35)] + [(x, bow(x), x, 35) for x in range(18, 51)]
    if fid == "5F":
        return wing + [(x, bow(x), x, 35) for x in range(15, 51)]
    if fid == "6F":
        return wing + [(x, bow(x), x, 35) for x in range(15, 22)] + [(22, 12, 50, 35)]
    if fid in ("7F", "8F", "9F"):
        return wing + [(15, 3, 16, 35), (17, 5, 21, 35), (22, 12, 49, 35), (50, 23, 50, 35)]
    return [(0, 23, 1, 35), (2, 12, 50, 35)]  # 10F, 11F, roof


def area(fid):
    return len({(x, z) for a, b, c, d in footprint(fid) for x in range(a, c + 1) for z in range(b, d + 1)})


def inner(fid):
    """Footprint less its outer ring, as rectangles: cream tiles inside, white slab edge outside."""
    cells = {(x, z) for a, b, c, d in footprint(fid) for x in range(a, c + 1) for z in range(b, d + 1)}
    keep = {(x, z) for x, z in cells if all((x + i, z + j) in cells for i in (-1, 0, 1) for j in (-1, 0, 1))}
    runs, out = {}, []
    for x in range(-1, 52):
        zs = sorted(z for a, z in keep if a == x)
        cur = []
        for z in zs:
            if cur and cur[-1][1] == z - 1:
                cur[-1][1] = z
            else:
                cur.append([z, z])
        now = {}
        for a, b in cur:
            now[(a, b)] = runs.pop((a, b), x)
        out += [(x0, a, x - 1, b) for (a, b), x0 in runs.items()]
        runs = now
    return out


# ------------------------------------------------------------------ structure
def structure():
    out = ["# Slabs, columns, basement"]
    out += [fill(1, -1, 2, 49, -1, 34, m + "stone_bricks"), fill(1, -6, 11, 49, -1, 35, m + "stone_bricks"),
            fill(2, -5, 12, 48, -5, 34, DARK), fill(2, -4, 12, 48, -1, 34, AIR),
            *[fill(x, -5, 13, x, -5, 17, WHITE) for x in range(20, 48, 3)], *[fill(x, -5, 29, x, -5, 33, WHITE) for x in range(23, 48, 3)],
            *[put(x, 0 - 1, z, LAMP) for x in range(18, 48, 7) for z in (16, 23, 30)]]
    for fid in IDS[1:-1]:
        y = LEVEL[fid]
        out += [fill(a, y, b, c, y, d, SLAB) for a, b, c, d in footprint(fid)]
        out += [fill(a, y, b, c, y, d, TILE) for a, b, c, d in inner(fid)]
    out += [fill(a, 51, b, c, 51, d, DARK) for a, b, c, d in footprint("11F")]
    for x in (2, 14, 21, 30, 39, 48):
        for z in (2, 5, 14, 22, 34):
            if z == 34 and x < 30 or z == 2 and x < 21 or z == 5 and x != 2:
                continue
            top = 50
            if z in (2, 5):
                top = 38 if x == 2 else 21
            out.append(fill(x, -5 if z >= 12 else STREET, z, x, top, z, WHITE))
    return out


def u_stair(cells_up, cells_down, start, step, axis, y, h, block, landing):
    """Two-flight stair. Flight 1 runs +step from `start-side`, flight 2 returns.
    cells_* are fixed-axis coordinates; `landing` lists run-axis cells of the half landing."""
    n1, n2, out = (h + 1) // 2, h // 2, []
    go, back = {("z", 1): ("south", "north"), ("x", -1): ("west", "east")}[(axis, step)]
    last = start  # run coordinate of the top step of flight 1

    def cell(c, r, yy, b):
        return put(c, yy, r, b) if axis == "z" else put(r, yy, c, b)
    for i in range(n1):
        for c in cells_up:
            out.append(cell(c, last - step * (n1 - 1 - i), y + 1 + i, f"{block}[facing={go}]"))
    for r in landing:
        for c in (*cells_up, *cells_down):
            out.append(cell(c, r, y + n1, SLAB))
    for i in range(n2):
        for c in cells_down:
            out.append(cell(c, last - step * i, y + n1 + 1 + i, f"{block}[facing={back}]"))
    return out, n1, n2


def walls(x1, y1, z1, x2, y2, z2, block=WHITE):
    return [fill(x1, y1, z1, x2, y2, z1, block), fill(x1, y1, z2, x2, y2, z2, block), fill(x1, y1, z1, x1, y2, z2, block), fill(x2, y1, z1, x2, y2, z2, block)]


def core():
    """Lifts, three stairs and toilets, identical x/z on every floor."""
    out = ["# Core: lifts, stairs, toilets"]
    q, b = m + "smooth_quartz_stairs", m + "stone_brick_stairs"
    # lift shafts: 3 passenger cars facing the lobby (east), 1 fireman's lift facing north
    out += [fill(10, -5, 26, 13, 50, 35, GREY), *[fill(11, -4, z, 12, 49, z + 1, AIR) for z in (27, 30, 33)],
            fill(17, -5, 30, 21, 50, 33, GREY), fill(18, -4, 31, 20, 49, 32, AIR)]
    for fid in IDS[:-1]:
        y, h = LEVEL[fid], height(fid)
        nxt = IDS[IDS.index(fid) + 1]
        if fid != "B1":
            out += [fill(5, y + 1, 26, 5, y + h - 1, 35, WHITE), fill(17, y + 1, 26, 17, y + h - 1, 35, WHITE),
                    fill(21, y + 1, 26, 21, y + h - 1, 35, WHITE), fill(18, y + 1, 34, 20, y + h - 1, 34, WHITE)]
        for z in (27, 30, 33):
            out += [fill(13, y + 1, z, 13, y + 2, z + 1, m + "iron_block"), put(14, y + 2, z - 1, m + "stone_button[facing=east]")]
        out.append(fill(19, y + 1, 30, 19, y + 2, 30, m + "iron_block"))
        if fid != "B1":
            # glass-fronted lobby, blue-green wall, vestibule for the fireman's lift
            out += [fill(14, y + 1, 26, 16, y + h - 1, 26, CLEAR), fill(15, y + 1, 26, 15, y + 2, 26, AIR),
                    fill(17, y + 1, 27, 17, y + h - 1, 34, TEAL), fill(18, y + 1, 26, 20, y + h - 1, 26, WHITE),
                    fill(19, y + 1, 26, 19, y + 2, 26, AIR), put(20, y + 1, 29, m + "red_concrete"), put(15, y + h, 30, LAMP)]
        if fid == "11F":
            continue
        # openings are cut before the flights so the steps stay in place
        ny, nh = LEVEL[nxt], height(nxt) if nxt != "RF" else 4
        up_next, dn = (nh + 1) // 2, h // 2
        top = nxt == "11F"
        out += [fill(6, ny, (31 if top else 33 - up_next), 7, ny, 34, AIR), fill(8, ny, 33 - dn, 9, ny, 34, AIR)]
        s, _, _ = u_stair((6, 7), (8, 9), 32, 1, "z", y, h, q, (33, 34))
        out += s
        if fid != "B1":
            out += [fill(49, ny, (29 if top else 31 - up_next), 49, ny, 31, AIR), fill(48, ny, 31 - dn, 48, ny, 31, AIR)]
            s, _, _ = u_stair((49,), (48,), 30, 1, "z", y, h, b, (31,))
            out += s
            if IDS.index(fid) <= IDS.index("8F"):
                last = nxt == "9F"
                out += [fill(8, ny, 2, (9 if last else 8 + up_next), ny, 2, AIR), fill(8, ny, 4, 8 + dn, ny, 4, AIR), put(8, ny, 3, AIR)]
                s, _, _ = u_stair((2,), (4,), 9, -1, "x", y, h, b, (8,))
                out += s + [put(8, y + (h + 1) // 2, 3, SLAB)]
    # stair enclosures
    for fid in IDS[1:-1]:
        y, h = LEVEL[fid], height(fid)
        out += [fill(47, y + 1, 26, 47, y + h - 1, 32, WHITE), fill(47, y + 1, 32, 49, y + h - 1, 32, WHITE)]
        if fid != "1F":
            out += [fill(47, y + 1, 26, 49, y + h - 1, 26, WHITE), fill(48, y + 1, 26, 49, y + 2, 26, AIR)]
        else:
            out.append(fill(48, y + 1, 27, 49, y + 2, 27, AIR))
        if IDS.index(fid) <= IDS.index("9F"):
            out += [fill(7, y + 1, 1, 14, y + h - 1, 1, GREY), fill(7, y + 1, 5, 14, y + h - 1, 5, WHITE), fill(7, y + 1, 1, 7, y + h - 1, 5, GREY),
                    fill(14, y + 1, 1, 14, y + h - 1, 5, WHITE), fill(9, y + 1, 3, 11, y + h - 1, 3, WHITE)]
            out.append(fill(14, y + 1, 3, 14, y + 2, 4, AIR) if fid != "2F" else fill(12, y + 1, 5, 13, y + 2, 5, AIR))
        # toilets
        zmax = 34
        out += [*walls(0, y + 1, 26, 5, y + h - 1, zmax), fill(3, y + 1, 26, 3, y + 2, 26, AIR), put(2, y + h, 31, LAMP)]
        if fid in ("3F", "4F", "5F", "6F", "7F"):
            out += [*walls(0, y + 1, 13, 3, y + h - 1, 22), fill(2, y + 1, 22, 2, y + 2, 22, AIR), put(2, y + h, 17, LAMP),
                    fill(1, y + 1, 20, 1, y + 2, 20, WHITE), sign(1, y + 2, 23, "south", "Men", "Disabled"), sign(2, y + 2, 25, "north", "Ladies")]
        else:
            out += [fill(1, y + 1, 30, 3, y + h - 1, 30, WHITE), fill(4, y + 1, 27, 4, y + 2, 29, AIR), sign(2, y + 2, 25, "north", "Toilets", "Men / Ladies", "Disabled")]
    return out


# ------------------------------------------------------------------ rooms
def room(fid, x1, z1, x2, z2, name, doors=(), front="", wall=WHITE, sub="", floor=None):
    """Walled room. doors: (side, coordinate) with side n/s/e/w; two blocks wide.
    front: side rebuilt in glass (labs and offices with glazed corridors)."""
    y, h = LEVEL[fid], height(fid)
    t = y + h - 1
    out = [fill(x1, y + 1, z1, x2, t, z1, wall), fill(x1, y + 1, z2, x2, t, z2, wall), fill(x1, y + 1, z1, x1, t, z2, wall), fill(x2, y + 1, z1, x2, t, z2, wall)]
    if floor:
        out.append(fill(x1 + 1, y, z1 + 1, x2 - 1, y, z2 - 1, floor))
    for s in front:
        a = {"n": (x1 + 1, z1, x2 - 1, z1), "s": (x1 + 1, z2, x2 - 1, z2), "w": (x1, z1 + 1, x1, z2 - 1), "e": (x2, z1 + 1, x2, z2 - 1)}[s]
        out.append(fill(a[0], y + 2, a[1], a[2], t, a[3], CLEAR))
    named = False
    for s, c in doors:
        if s in "ns":
            z = z1 if s == "n" else z2
            out.append(fill(c, y + 1, z, c + 1, y + 2, z, AIR))
            pos = (c - 1, z - 1 if s == "n" else z + 1, "north" if s == "n" else "south")
        else:
            x = x1 if s == "w" else x2
            out.append(fill(x, y + 1, c, x, y + 2, c + 1, AIR))
            pos = (x - 1 if s == "w" else x + 1, c - 1, "west" if s == "w" else "east")
        if name and not named:
            named = True
            out.append(sign(pos[0], y + 2, pos[1], pos[2], name, *([sub] if isinstance(sub, str) else sub)))
    out += [put(x, y + h, z, LAMP) for x in range(x1 + 3, x2 - 1, 5) for z in range(z1 + 3, z2 - 1, 5)]
    return out


def benches_ns(fid, x1, x2, z1, z2):
    """Computer lab: two double-sided benches running north-south (14 seats a side)."""
    y, out = LEVEL[fid] + 1, []
    for c in (x1 + 2, x2 - 2):
        out += [fill(c, y, z1, c, y, z2, m + "smooth_quartz_slab[type=top]"), fill(c, y + 1, z1, c, y + 1, z2, m + "black_carpet"),
                *[fill(c - s, y, z1, c - s, y, z2, m + f"warped_stairs[facing={'west' if s > 0 else 'east'}]") for s in (1, -1)]]
    return out


def rows(fid, xs, z1, z2, seat="dark_oak_stairs", table=True):
    """Seats facing west (screen at the west end), tables in front of them."""
    y, out = LEVEL[fid] + 1, []
    for x in xs:
        if table:
            out.append(fill(x - 1, y, z1, x - 1, y, z2, m + "smooth_quartz_slab[type=top]"))
        out.append(fill(x, y, z1, x, y, z2, m + f"{seat}[facing=east]"))
    return out


def table(fid, x1, z1, x2, z2, block="oak_slab[type=top]"):
    y = LEVEL[fid] + 1
    return [fill(x1, y, z1, x2, y, z2, m + block)]


def lecture_hall(fid):
    y, h, n = LEVEL[fid], height(fid), fid[0]
    acoustic = m + "white_terracotta"
    out = room(fid, 20, 1, 48, 14, f"IF-{n}M210", [("w", 11), ("w", 3), ("s", 30), ("s", 42)], wall=acoustic, sub=("Lecture Hall", "210 seats"), floor=TILE)
    out += [fill(45, y + 1, 5, 48, y + h - 1, 5, acoustic), fill(45, y + 1, 10, 48, y + h - 1, 10, acoustic),
            fill(45, y + 1, 1, 45, y + h - 1, 14, acoustic), fill(45, y + 1, 7, 45, y + 2, 8, AIR), fill(48, y + 1, 7, 48, y + 2, 8, AIR),
            fill(45, y + 1, 12, 45, y + 2, 12, AIR),
            # stage and screen at the west end, seats rise towards the east
            fill(21, y + 1, 5, 23, y + 1, 10, m + "smooth_quartz_slab"), fill(21, y + 2, 6, 21, y + 3, 9, WHITE), put(23, y + 1, 4, m + "dark_oak_planks")]
    for i, x in enumerate(range(28, 44, 2)):
        lift = int(i >= 3)
        if lift:
            out.append(fill(x, y + 1, 2, x + 1, y + 1, 13, TILE))
        for z in (2, 9):
            out.append(fill(x, y + 1 + lift, z, x, y + 1 + lift, z + 4, m + "warped_stairs[facing=east]"))
    out += [fill(33, y + 1, 7, 33, y + 1, 8, m + "smooth_sandstone_slab"), fill(44, y + 1, 7, 44, y + 1, 8, m + "smooth_sandstone_slab"), fill(45, y + 1, 7, 45, y + 3, 8, AIR)]
    return out


def tiles(fid, cells):
    """Grey accent tiles of the cream corridor floor (VR tour)."""
    y, ok = LEVEL[fid], {(x, z) for a, b, c, d in footprint(fid) for x in range(a, c + 1) for z in range(b, d + 1)}
    return [put(x, y, z, DARK if (x + z) % 2 else GREY) for x, z in cells if (x, z) in ok]


CORRIDOR = [(x, z) for x in range(1, 47, 3) for z in (23, 25) if (x + z) % 4 != 1] + [(x, z) for x in (16, 18, 19) for z in range(4, 22, 3)]


def interiors():
    out = ["# Rooms per floor, read from the rectified plans"]
    R = room
    # ---- 1F
    f = "1F"
    out += [fill(0, 1, 1, 0, 3, 35, GREY), *tiles(f, [(x, z) for x in range(11, 46, 3) for z in range(10, 22, 3)] + [(x, z) for x in range(11, 20, 3) for z in (3, 7)]),
            *R(f, 2, 1, 9, 10, "IF-109", [("e", 7)], front="e", sub=("Student Union", "(SMO)")), *table(f, 4, 4, 6, 5),
            fill(9, 1, 11, 9, 1, 16, m + "oak_planks"), fill(2, 1, 16, 7, 1, 16, m + "oak_planks"), *table(f, 4, 12, 6, 14), sign(1, 2, 13, "east", "Co-working", "space"),
            # lift lobby behind the glass doors, control rooms, recycle room
            fill(10, 1, 22, 21, 3, 22, CLEAR), fill(14, 1, 22, 15, 2, 22, AIR), fill(10, 1, 22, 10, 3, 26, CLEAR), fill(21, 1, 22, 21, 3, 26, WHITE),
            *R(f, 21, 22, 26, 29, "IF-115", [("n", 24)], sub="Control Room"), *R(f, 26, 22, 29, 29, "IF-112", [("n", 27)]),
            *R(f, 29, 22, 34, 29, "IF-111", [("n", 31)], sub="Security"), *R(f, 21, 29, 35, 34, "", [("s", 33)], wall=GREY),
            *R(f, 35, 29, 39, 34, "Recycle Room", [("e", 31)], sub="ห้องคัดแยกขยะ"), sign(32, 2, 36, "south", "Electrical /", "Generator /", "Pump room"),
            # canteen-style tables of the undercroft
            *[c for x, z in ((31, 16), (35, 16), (31, 19), (35, 19)) for c in (*table(f, x, z, x + 2, z, "quartz_slab[type=top]"), fill(x, 1, z - 1, x + 2, 1, z - 1, m + "light_blue_carpet"), fill(x, 1, z + 1, x + 2, 1, z + 1, m + "light_blue_carpet"))],
            *[c for x in (43, 46) for z in (14, 17, 20) for c in table(f, x, z, x, z + 1, "quartz_slab[type=top]")], *[c for z in (23, 26) for c in table(f, 36, z, 36, z + 1, "quartz_slab[type=top]")],
            fill(19, 1, 19, 20, 1, 19, m + "dark_oak_stairs[facing=south]"), fill(23, 1, 18, 24, 1, 18, m + "dark_oak_planks"), sign(24, 1, 17, "north", "Reception"),
            # wheelchair ramp and the open garden beside the blue stair wall
            fill(18, 1, 5, 23, 1, 5, m + "iron_bars"), fill(18, 1, 8, 22, 1, 8, m + "iron_bars"), fill(19, 0, 6, 23, 0, 7, METAL),
            fill(15, 0, 1, 19, 0, 4, m + "grass_block"), put(17, 1, 2, m + "flowering_azalea"), put(16, 1, 3, m + "fern"), fill(15, 1, 5, 17, 1, 5, m + "iron_bars")]
    # ---- 2F
    f, y = "2F", 4
    out += [*tiles(f, [(x, z) for x in range(14, 41, 3) for z in (15, 24)] + [(x, 27) for x in range(24, 46, 4)]),
            fill(1, y, 6, 13, y, 12, m + "green_wool"), *[c for x in (4, 9) for z in (7, 10) for c in table(f, x, z, x + 2, z, "quartz_slab[type=top]")], sign(11, y + 2, 12, "north", "Terrace"),
            fill(0, y + 1, 1, 0, y + 1, 22, CLEAR), fill(0, y + 1, 1, 6, y + 1, 1, CLEAR), fill(14, y + 1, 6, 14, y + 1, 12, CLEAR), fill(15, y + 1, 14, 20, y + 1, 14, m + "iron_bars"),
            *R(f, 2, 13, 12, 22, "IF-208", [("e", 17)], front="e", sub="Library"), *[fill(x, y + 1, 15, x, y + 2, 20, m + "bookshelf") for x in (4, 7)], fill(13, y + 1, 13, 14, y + 3, 13, WHITE), fill(13, y + 1, 13, 13, y + 2, 13, AIR),
            *R(f, 20, 17, 29, 26, "IF-210", [("w", 20)], front="wn", sub=("Academic", "Office")), *table(f, 23, 20, 27, 20), *table(f, 23, 23, 27, 23),
            *R(f, 32, 17, 39, 26, "IF-211", [("w", 21)], front="wn", sub="Dean's Office"), *table(f, 34, 20, 37, 20), *table(f, 34, 23, 37, 23),
            fill(27, y + 1, 14, 37, y + 3, 14, WHITE), fill(27, y + 1, 10, 27, y + 3, 14, WHITE), fill(37, y + 1, 7, 37, y + 3, 14, WHITE), fill(35, y + 1, 14, 36, y + 2, 14, AIR),
            sign(34, y + 2, 15, "south", "IF-212", "Meeting Room", "30 seats"), *table(f, 30, 11, 34, 12, "dark_oak_slab[type=top]"),
            *[c for a, b, n in ((5, 9, "IF-215"), (11, 14, "IF-216"), (14, 18, "IF-217"), (18, 22, "IF-218"), (22, 26, "IF-219")) for c in (*R(f, 41, a, 48, b, n, [("w", b - 2)], sub="Executive"), *table(f, 45, a + 2, 45, b - 1))],
            *R(f, 21, 26, 24, 30, "", [("e", 28)]), *R(f, 26, 28, 30, 34, "Storage", [("n", 28)]), *R(f, 30, 28, 34, 34, "", [("n", 32)]), *R(f, 34, 28, 38, 34, "IF-223", [("n", 36)], sub="Executive"),
            *R(f, 38, 28, 42, 34, "Toilets", [("n", 40)]), fill(39, y + 1, 31, 40, y + 3, 31, WHITE), *R(f, 42, 28, 47, 34, "IF-220", [("n", 44)], sub="Dining"), *table(f, 44, 31, 45, 32)]
    # ---- 3F / 4F
    for f in ("3F", "4F"):
        y, h, n = LEVEL[f], height(f), f[0]
        out += [*tiles(f, CORRIDOR + [(x, z) for x in range(22, 47, 4) for z in (15, 17)]), *lecture_hall(f),
                *R(f, 2, 5, 14, 19, f"IF-{n}C04", [("e", 16), ("e", 8)], sub=("Computer Lab", "55 seats" if n == "3" else "45 seats"))]
        for x in (5, 8, 11):
            out += [fill(x, y + 1, 8, x, y + 1, 16, m + "smooth_quartz_slab[type=top]"), fill(x, y + 2, 8, x, y + 2, 16, m + "black_carpet"), fill(x + 1, y + 1, 8, x + 1, y + 1, 16, m + "warped_stairs[facing=east]")]
        out += [*R(f, 3, 19, 10, 22, "Server Room" if n == "4" else "", [("s", 6)]), *R(f, 10, 19, 14, 22, "", [("s", 12)]),
                fill(20, y + 1, 18, 20, y + h - 1, 26, WHITE)]
        for a, b, k in ((21, 30, "01"), (30, 39, "02"), (39, 48, "03")):
            out += [*R(f, a, 18, b, 34, f"IF-{n}C{k}", [("n", a + 2), ("n", b - 3)], sub=("Computer Lab", "55 seats"), wall=WHITE), *benches_ns(f, a + 1, b - 1, 21, 32), put(b - 3, y + 1, 20, m + "dark_oak_planks")]
    # ---- 5F - 7F
    use = {"5F": {"01": ("60 seats",), "02": ("60 seats",), "03": ("60 seats",), "04": ("40 seats",), "05": ("100 seats",)},
           "6F": {"01": ("60 seats",), "02": ("60 seats",), "03": ("60 seats",), "04": ("60 seats",), "05": ("100 seats",)},
           "7F": {"01": ("Lecture Room", "60 seats"), "02": ("FabLab /", "Vision Lab"), "03": ("Creative", "Co-Working"), "04": ("DMI Lab",), "05": ("Lecture Room", "100 seats")}}
    for f in ("5F", "6F", "7F"):
        y, n = LEVEL[f], f[0]
        top = 14 if f == "5F" else 13
        if f == "5F":
            out += lecture_hall(f)
        s = {k: v if f == "7F" else ("Lecture Room", *v) for k, v in use[f].items()}
        out += [*tiles(f, CORRIDOR), *R(f, 2, 5, 14, 22, f"IF-{n}T05", [("e", 13), ("e", 19)], sub=s["05"]), *rows(f, range(6, 13, 2), 7, 12), *rows(f, range(6, 13, 2), 15, 20),
                *R(f, 21, top, 24, 17, "", [("w", 15)]), *R(f, 21, 17, 24, 22, "", [("w", 19)]),
                *R(f, 24, top, 34, 22, f"IF-{n}T04", [("s", 26), ("s", 32)], sub=s["04"]), *R(f, 34, top, 48, 22, f"IF-{n}T03", [("s", 36), ("s", 45)], sub=s["03"]),
                *R(f, 21, 26, 34, 34, f"IF-{n}T01", [("n", 23), ("n", 31)], sub=s["01"]), *R(f, 34, 26, 47, 34, f"IF-{n}T02", [("n", 36), ("n", 44)], sub=s["02"]),
                *rows(f, range(25, 33, 2), 28, 32)]
        if f != "7F":
            out += [*rows(f, range(28, 33, 2), 16, 20), *rows(f, range(38, 46, 2), 16, 20), *rows(f, range(38, 46, 2), 28, 32)]
    y = LEVEL["7F"]
    out += [  # 7F uses: DMI Lab (AR/VR demo), FabLab + robot arm, co-working
        fill(25, y, 14, 33, y, 21, m + "cyan_wool"), *table("7F", 26, 15, 31, 15), fill(26, y + 2, 15, 26, y + 2, 15, m + "redstone_lamp"), put(29, y + 2, 15, BLACK), fill(27, y + 1, 18, 28, y + 1, 19, m + "smooth_stone_slab"), put(31, y + 1, 18, m + "lectern"),
        *table("7F", 36, 29, 40, 29), put(37, y + 2, 29, m + "crafting_table"), put(39, y + 2, 29, m + "crafter"), put(43, y + 1, 31, m + "iron_block"), put(43, y + 2, 31, m + "lightning_rod[facing=up]"), put(45, y + 1, 32, m + "smithing_table"),
        *[c for x in (36, 40, 44) for c in (*table("7F", x, 16, x + 1, 17), fill(x, y + 1, 18, x + 1, y + 1, 18, m + "lime_wool"))]]
    # ---- 8F research labs
    f, y = "8F", LEVEL["8F"]
    out += [*tiles(f, CORRIDOR), *R(f, 2, 5, 14, 13, "IF-8R08", [("e", 9)], front="e", sub="ISERL"), *R(f, 2, 13, 14, 22, "IF-8R07", [("e", 18)], front="e", sub=("Eastern", "Software Park")),
            *R(f, 17, 5, 21, 8, "", [("w", 6)]), *R(f, 17, 8, 21, 11, "", [("w", 9)])]
    for a, b, n1, u1, n2, u2 in ((21, 30, "IF-8R06", "MADI Lab", "IF-8R01", "CIL"), (30, 39, "IF-8R05", "Research Lab", "IF-8R02", "Meeting Room"), (39, 48, "IF-8R04", "KST Lab", "IF-8R03", "MCI Lab")):
        out += [*R(f, a, 13, b, 22, n1, [("s", a + 4)], front="s", sub=u1), *table(f, a + 3, 16, b - 3, 17, "quartz_slab[type=top]"),
                *R(f, a, 26, min(b, 47), 34, n2, [("n", a + 4)], front="n", sub=u2), *table(f, a + 3, 30, b - 4, 31, "quartz_slab[type=top]")]
    out += [*table(f, 5, 8, 11, 8), *table(f, 5, 10, 11, 10), *table(f, 5, 16, 11, 16), *table(f, 5, 19, 11, 19)]
    # ---- 9F lecturers' offices: 2 west, 3 north, 3 south groups (2568 fire plan, schematic)
    f = "9F"
    out += tiles(f, CORRIDOR)
    for a, b, d in ((2, 7, "w"), (8, 14, "e")):
        out += [*R(f, a, 6, b, 22, "Lecturers", [("s", a + 3)], sub="ห้องพักอาจารย์"), *table(f, a + 2, 9, a + 3, 9), *table(f, a + 2, 13, a + 3, 13), *table(f, a + 2, 17, a + 3, 17)]
    for a, b in ((21, 29), (30, 38), (39, 47)):
        out += [*R(f, a, 13, b, 22, "Lecturers", [("s", a + 4)], sub="ห้องพักอาจารย์"), *R(f, a, 26, b, 34, "Lecturers", [("n", a + 4)], sub="ห้องพักอาจารย์")]
        out += [c for z in (16, 19, 29, 32) for x in (a + 2, b - 3) for c in table(f, x, z, x + 1, z)]
    # ---- 10F
    f = "10F"
    low = [(x, z) for x, z in CORRIDOR if z >= 14]
    out += [*tiles(f, low), *R(f, 2, 13, 11, 18, "IF-1011", [("e", 15)]), *R(f, 2, 18, 11, 22, "IF-1010", [("s", 9)], sub="Dining"), *table(f, 4, 20, 8, 20),
            *R(f, 21, 13, 34, 22, "IF-10M56", [("s", 22), ("s", 31)], sub=("Meeting Room", "56 seats")), *table(f, 24, 16, 31, 19, "dark_oak_slab[type=top]"),
            *R(f, 34, 13, 39, 22, "IF-1009", [("s", 36)], sub="Dining"), *table(f, 36, 16, 37, 19), *R(f, 39, 13, 48, 22, "IF-1008", [("s", 43)], sub="Hall of Fame"), *table(f, 42, 17, 45, 18, "dark_oak_slab[type=top]"),
            *R(f, 21, 26, 30, 34, "IF-10M32", [("n", 27)], sub=("Meeting Room", "32 seats")), *table(f, 24, 29, 27, 31, "dark_oak_slab[type=top]"),
            *R(f, 30, 26, 47, 34, "IF-10M60", [("n", 32), ("n", 45)], sub=("Meeting Room", "60 seats")), *rows(f, range(35, 46, 2), 28, 32)]
    # ---- 11F
    f, y, t = "11F", 43, 50
    out += [*tiles(f, [(x, 14) for x in range(12, 48, 3)] + [(x, z) for x in (12, 15) for z in range(17, 25, 3)]),
            *R(f, 3, 13, 10, 23, "IF-1109", [("s", 6)]), *R(f, 17, 16, 21, 20, "", [("s", 18)]),
            *R(f, 21, 16, 47, 34, "IF-11M280", [("n", 26), ("n", 33), ("n", 42), ("w", 23), ("e", 24)], sub=("Multipurpose", "280 seats")),
            fill(22, y + 1, 20, 24, y + 1, 30, m + "dark_oak_slab"), fill(22, y + 3, 22, 22, y + 5, 28, WHITE), put(12, y + 1, 14, m + "red_concrete"),
            *[c for a, b in ((18, 24), (27, 32)) for c in rows(f, range(28, 46, 2), a, b, table=False)]]
    return out


# ------------------------------------------------------------------ outside skin
def windows(fid, lo=1, tall=3):
    """y range of glazing: always 3 high, extra storey height becomes a white head beam."""
    y = LEVEL[fid]
    return y + lo, y + tall


def tower():
    out = ["# Tower and NW wing facades"]
    mid = IDS[IDS.index("2F"):IDS.index("RF")]
    # --- west: open balconies (3F-9F), solid toilet stack, small windows in the south part
    for fid in IDS[2:-1]:
        y, h = LEVEL[fid], height(fid)
        a, b = windows(fid)
        if fid in ("3F", "4F", "5F", "6F", "7F", "8F", "9F"):
            end = 12 if fid in ("3F", "4F", "5F", "6F", "7F") else 22
            out += [fill(2, y + 1, 5, 2, y + h - 1, end, WHITE), fill(2, a, 7, 2, b, end - 1, WIN), fill(2, y + 1, 5, 6, y + h - 1, 5, WHITE), fill(3, a, 5, 5, b, 5, WIN),
                    fill(0, y + 1, 3, 0, y + 1, end, m + "iron_bars"), fill(0, y + 1, 3, 6, y + 1, 3, m + "iron_bars")]
            if end == 12:
                out.append(fill(0, y + 1, 13, 0, y + h - 1, 22, GREY))
        elif fid == "10F":
            out += [fill(2, y + 1, 13, 2, y + h - 1, 22, WHITE), fill(2, a, 14, 2, b, 21, NIGHT)]
        elif fid == "11F":
            out += [fill(2, y + 1, 12, 2, 50, 23, WHITE), fill(2, a, 14, 2, b, 22, NIGHT)]
        out += [fill(0, y + 1, 23, 0, y + h - 1, 25, WIN), fill(0, y + 1, 26, 0, (50 if fid == "11F" else y + h - 1), 35, GREY),
                *[put(0, y + 3, z, WIN) for z in (28, 30, 32, 34)]]
    # --- south: blank grey wall with the glazed stair and lift lobby, then balconies / dark screen
    out += [fill(0, 1, 35, 20, 50, 35, GREY), fill(6, 1, 35, 9, 45, 35, WIN), fill(14, 1, 35, 16, 45, 35, WIN),
            ]
    for fid in mid:
        y, h = LEVEL[fid], height(fid)
        a, b = windows(fid)
        if fid == "11F":
            out += [fill(21, y, 35, 50, 50, 35, WHITE), *[fill(x, y + 2, 35, x, y + 4, 35, NIGHT) for x in (24, 27, 30, 33, 36)]]
            continue
        out += [fill(21, y + 1, 34, 48, y + h - 1, 34, WHITE), fill(22, a, 34, 47, b, 34, NIGHT), *[fill(x, y + 1, 34, x, y + h - 1, 34, WHITE) for x in (26, 30, 34, 39, 43)],
                fill(21, y, 35, 50, y, 36, SLAB), fill(21, y + 1, 36, 35, y + 1, 36, m + "iron_bars"), fill(36, y + 1, 36, 50, y + h - 1, 36, BLACK), fill(50, y + 1, 33, 50, y + h - 1, 35, GREY)]
    # --- east end: shear wall, stair window slot, blue fin, dark louvres, recessed windows with white ledges
    out += [fill(50, -1, 31, 50, 51, 35, GREY), fill(50, 1, 29, 50, 50, 30, WIN), *[fill(50, LEVEL[f], 29, 50, LEVEL[f], 30, WHITE) for f in mid], fill(50, -1, 28, 51, 52, 28, BLUE)]
    for fid in ("6F", "7F", "8F", "9F", "10F"):
        y, h = LEVEL[fid], height(fid)
        a, b = windows(fid)
        out += [fill(50, y + 1, 23, 50, y + h - 1, 27, BLACK), fill(48, y + 1, 13, 48, y + h - 1, 22, WHITE), fill(48, a, 14, 48, b, 21, WIN), fill(48, y + 1, 18, 48, y + h - 1, 18, WHITE),
                fill(49, y, 12, 50, y, 27, SLAB), fill(22, y, 12, 50, y, 12, SLAB), fill(49, y + 1, 22, 49, y + h - 1, 22, WHITE)]
        # north long side: bright bays east of the stepped grey frame, dark glazing west of it
        out += [fill(21, y + 1, 13, 48, y + h - 1, 13, WHITE), fill(26, a, 13, 47, b, 13, WIN), *[fill(x, y + 1, 13, x, y + h - 1, 13, WHITE) for x in (30, 34, 39, 43)],
                fill(21, a, 13, 23, b, 13, NIGHT), fill(24, y, 12, 25, y + h - 1, 13, DARK)]
    # 10F west part above the wing roof
    y = LEVEL["10F"]
    out += [fill(2, y + 1, 12, 23, y + 3, 12, NIGHT), *[fill(x, y + 1, 12, x, y + 3, 12, DARK) for x in range(2, 24, 4)], fill(2, y, 12, 23, y, 12, SLAB)]
    # 11F: ribbon window, then the windowless louvred sign band; plant screen to the west
    y = LEVEL["11F"]
    band = m + "polished_andesite"
    out += [fill(2, y, 11, 50, y, 12, SLAB), fill(21, y + 1, 12, 50, y + 3, 12, WIN), *[fill(x, y + 1, 12, x, y + 3, 12, WHITE) for x in (27, 33, 39, 45, 50)],
            fill(50, y, 12, 51, y, 27, SLAB), fill(50, y + 1, 13, 50, y + 3, 27, WIN), *[fill(50, y + 1, z, 50, y + 3, z, WHITE) for z in (17, 22)],
            fill(20, y + 4, 12, 50, y + 4, 12, SLAB), fill(50, y + 4, 12, 50, y + 4, 27, SLAB), fill(20, y + 5, 12, 50, y + 7, 12, GREY), fill(50, y + 5, 12, 50, y + 7, 27, GREY),
            fill(20, y + 5, 12, 50, y + 5, 12, band), fill(20, y + 7, 12, 50, y + 7, 12, band), fill(50, y + 5, 13, 50, y + 5, 22, band), fill(50, y + 7, 13, 50, y + 7, 22, band),
            fill(50, y + 5, 23, 50, y + 7, 27, BLACK), fill(20, y, 11, 21, y + 7, 12, DARK), fill(20, y, 11, 25, y, 12, DARK),
            fill(2, y + 1, 12, 19, y + 3, 12, NIGHT), fill(2, y + 4, 12, 19, y + 4, 12, SLAB), fill(2, y + 5, 12, 19, y + 7, 12, BLACK), *[fill(x, y + 1, 12, x, y + 7, 12, WHITE) for x in (2, 8, 14)]]
    # --- NW wing north side: grey stair block, window slot, blue fin, glazed corner box (8F-9F)
    out += [fill(7, STREET + 1, 1, 11, 40, 1, GREY), fill(7, STREET + 1, 1, 7, 40, 5, GREY), fill(12, 1, 1, 13, 38, 1, WIN), *[fill(12, LEVEL[f], 1, 13, LEVEL[f], 1, WHITE) for f in IDS[1:11]],
            fill(14, STREET + 1, 0, 14, 40, 5, BLUE), *[c for f in ("1F", "3F", "4F", "5F", "6F", "7F", "8F", "9F") for c in [fill(14, LEVEL[f] + 1, 3, 14, LEVEL[f] + 2, 4, AIR)]],
            *[fill(a, 39, b, c, 39, d, METAL) for a, b, c, d in ((0, 3, 6, 11), (0, 12, 1, 22), (7, 1, 14, 11), (15, 3, 16, 11), (17, 5, 21, 11))], fill(8, 40, 1, 14, 40, 5, METAL), fill(12, 40, 0, 14, 40, 1, BLUE), fill(0, 40, 3, 6, 40, 3, WHITE), fill(0, 40, 3, 0, 40, 22, WHITE)]
    for fid in ("7F", "8F", "9F"):
        y, h = LEVEL[fid], height(fid)
        g = NIGHT if fid == "7F" else WIN
        out += [fill(15, y + 1, 3, 16, y + h - 1, 3, WHITE), fill(15, y + 1, 3, 16, y + 3, 3, WIN), fill(17, y + 1, 5, 21, y + h - 1, 5, g), fill(21, y + 1, 5, 21, y + h - 1, 12, g), fill(17, y + 1, 3, 17, y + h - 1, 5, WHITE)]
        if fid != "7F":
            out += [fill(17, y, 4, 22, y, 4, MINT), fill(22, y, 4, 22, y, 12, MINT), fill(17, y + 1, 4, 22, y + h - 1, 4, WIN), fill(22, y + 1, 4, 22, y + h - 1, 12, WIN)]
    out += [fill(17, 38, 4, 22, 38, 4, MINT), fill(22, 38, 4, 22, 38, 12, MINT), fill(17, 39, 4, 22, 39, 12, SLAB)]
    # 6F lobby end behind the cap roof
    out += [fill(15, 23, 1, 21, 25, 1, NIGHT), fill(21, 23, 1, 21, 25, 12, NIGHT), *[fill(x, 23, 1, x, 25, 1, DARK) for x in (15, 18, 21)]]
    # 1F west and south walls (service rooms); the east part of the south side is open
    out += [fill(0, STREET + 1, 1, 0, 3, 35, GREY), fill(0, STREET + 1, 1, 7, 3, 1, GREY), fill(2, 2, 1, 5, 3, 1, NIGHT), fill(0, STREET + 1, 35, 39, 0, 35, GREY), fill(21, 1, 35, 39, 3, 35, GREY),
            fill(24, 1, 35, 26, 3, 35, m + "iron_bars"), fill(33, 1, 35, 34, 2, 35, AIR), fill(46, 1, 35, 47, 3, 35, WHITE), fill(40, 1, 35, 45, 1, 35, m + "iron_bars")]
    return out


def podium():
    out = ["# Podium, cap roof, C-Arch, entrance canopy"]
    panel = GREY
    # north colonnade and east piers
    out += [fill(x, STREET, 1, x + 1, 9, 2, WHITE) for x in (21, 30, 39, 48)]
    out += [fill(49, STREET, z, 50, 8, z + 1, WHITE) for z in (13, 22)]
    # 2F level: glass screens between the piers (open behind), window band on the east
    out += [fill(15, 4, 1, 50, 4, 2, WHITE), fill(15, 5, 1, 50, 8, 1, WIN), *[fill(x, 5, 1, x, 8, 1, DARK) for x in range(15, 50, 3)], *[fill(x, 5, 1, x + 1, 8, 2, WHITE) for x in (21, 30, 39, 48)]]
    out += [fill(x, 5, curve2f(x), x, 8, curve2f(x), NIGHT) for x in range(21, 51)]
    out += [fill(50, 4, 1, 50, 5, 27, WHITE), fill(51, 4, 5, 51, 4, 27, WHITE), fill(50, 6, 5, 50, 7, 27, NIGHT), fill(50, 8, 1, 50, 8, 27, WHITE), fill(50, 5, 2, 50, 8, 4, WIN), *[fill(50, 6, z, 50, 7, z, WHITE) for z in (9, 13, 18, 22)]]
    # 3F dark band above a white ledge; 4F-5F panel box one block proud
    for x in range(18, 51):
        n = bow(x)
        out += [fill(x, 9, n - 1, x, 9, n, SLAB), fill(x, 10, n, x, 12, n, WIN if x % 4 else DARK)]
        if x >= 24:
            out.append(fill(x, 13, n - 1, x, 21, n - 1, panel))
        else:
            out.append(fill(x, 13, n, x, 21, n, WIN if x % 3 else DARK))
            out += [put(x, k, n, MINT) for k in (13, 17)]
    out += [fill(15, 9, 1, 17, 9, 2, SLAB), fill(15, 10, 2, 17, 16, 2, WIN), fill(15, 13, 2, 17, 13, 2, MINT), *[fill(x, 17, bow(x), x, 21, bow(x), WIN) for x in (15, 16, 17)],
            fill(50, 9, 0, 51, 9, 27, SLAB), fill(50, 10, 0, 50, 12, 14, WIN), *[fill(50, 10, z, 50, 12, z, DARK) for z in range(0, 15, 4)],
            fill(51, 13, -1, 51, 21, 14, panel), fill(50, 13, -1, 51, 21, -1, panel)]
    # strip windows and cobalt strips
    for a, b, y in ((27, 29, 19), (31, 35, 15), (37, 39, 17), (42, 45, 15), (44, 46, 20)):
        out += [put(x, y, bow(x) - 1, MINT) for x in range(a, b + 1)]
    for a, b, y in ((25, 28, 14), (30, 33, 17), (35, 39, 14), (33, 36, 20), (40, 43, 18), (46, 49, 16)):
        out += [put(x, y, bow(x) - 1, BLUE) for x in range(a, b + 1)]
    out += [fill(51, y, a, 51, y, b, MINT) for a, b, y in ((1, 3, 16), (5, 7, 16), (1, 3, 20), (9, 11, 20))]
    out += [fill(51, y, a, 51, y, b, BLUE) for a, b, y in ((1, 5, 18), (8, 12, 17), (4, 7, 14), (10, 13, 14), (5, 8, 20))]
    # tall curtain wall behind the arch, two bays with a grey fin
    out += [fill(50, 10, 15, 50, 21, 27, WIN), *[fill(50, k, 15, 50, k, 27, MINT) for k in (13, 17)], *[fill(50, 10, z, 50, 21, z, DARK) for z in (15, 18, 21, 27)], fill(50, 10, 23, 51, 21, 24, panel)]
    # cap roof at the 6F floor: bowed north edge, straight east edge
    for x in range(12, 56):
        n = bow(x) - 3 if x <= 50 else -3
        out += [fill(x, 22, n, x, 22, (0 if x < 22 else 11) if x <= 50 else 27, panel), put(x, 23, n, METAL)]
    out += [fill(12, 22, -2, 14, 22, 0, AIR), fill(55, 23, -3, 55, 23, 27, METAL), fill(22, 23, 1, 50, 23, 1, WHITE), fill(50, 23, 1, 50, 23, 11, WHITE),
            *[fill(x, 23, 2, x, 23, 10, m + "smooth_stone_slab") for x in range(23, 50, 2)]]
    # entrance canopy over the steps, oculus with its ring of six columns
    for z in range(1, 28):
        edge = 55 if z >= 12 else 52 + round(z * 0.25)
        out += [fill(51, 8, z, edge, 8, z, panel), put(edge, 9, z, METAL)]
    out += [fill(52, 8, 19, 54, 8, 21, AIR), *[fill(x, STREET + 1, z, x, 7, z, m + "quartz_pillar") for x, z in ((51, 19), (51, 21), (53, 18), (53, 22), (55, 19), (55, 21), (53, 5))]]
    # C-Arch: five ribs joining cap and canopy, bulging south to the corner of the tower
    seen = set()
    for t in range(0, 361):
        r = math.radians(t / 2)
        for k in (0, 1):
            z, y = round(23 + (12 - k) * math.sin(r)), round(15.5 + (7.5 - k) * math.cos(r))
            for x in (51, 53, 55):
                if (x, y, z) not in seen and z >= 23:
                    seen.add((x, y, z))
                    out.append(put(x, y, z, METAL if x == 55 else WHITE))
    # driveway under the building, front steps, terrace rail
    out += [fill(23, -1, 1, 50, -1, 11, m + "stone_bricks"), fill(23, 0, 1, 50, 0, 8, METAL), fill(46, 0, 9, 50, 0, 11, AIR), fill(46, -1, 9, 50, -1, 11, AIR),
            fill(46, 0, 9, 46, 0, 11, m + "smooth_quartz_stairs[facing=west]"), fill(47, -1, 9, 50, -1, 11, SLAB), fill(51, -1, 9, 51, -1, 11, m + "smooth_quartz_stairs[facing=west]"),
            fill(23, STREET, 1, 50, STREET, 11, m + "stone_bricks"), fill(50, 1, 12, 50, 1, 27, MINT), fill(46, -1, 12, 50, 0, 12, WHITE), fill(51, -1, 12, 51, -1, 27, WHITE),
            put(47, 0, 9, m + "potted_fern"), put(47, 0, 11, m + "potted_fern"),
            *[fill(57, STREET + 1, z, 57, 7, z, m + "iron_bars") for z in (24, 26, 28)], *[put(57, 7, z, m + f"{c}_wool") for z, c in ((24, "red"), (26, "white"), (28, "blue"))],
            label(33.0, 18.2, -3.3, "คณะวิทยาการสารสนเทศ\nFACULTY OF INFORMATICS", 180.0, 1.4)]
    return out


def roof():
    dark, half = m + "polished_deepslate", m + "polished_deepslate_slab"
    out = ["# Roof: overhanging curved roof on the road half, open plant deck on the west half",
           fill(2, 52, 12, 19, 52, 12, WHITE), fill(2, 52, 12, 2, 52, 23, WHITE), fill(0, 51, 23, 0, 52, 35, WHITE), fill(0, 52, 35, 19, 52, 35, WHITE),
           fill(3, 51, 14, 18, 51, 21, m + "stone"), *[fill(x, 52, z, x + 1, 53, z + 1, m + "iron_block") for x in (5, 9, 13) for z in (14, 17, 20)],
           *[fill(9, 52, z, 17, 52, z, m + "iron_block") for z in (26, 28, 30)]]
    for a, b, y in ((19, 28, 52), (29, 39, 53), (40, 53, 54)):
        if y > 52:
            out += [fill(a, 52, z, min(b, 50), y - 1, z, WHITE) for z in (12, 35)]
        out += [fill(a, y, 10, b, y, 37, dark), fill(a, y + 1, 12, min(b, 51), y + 1, 35, half)]
        out += [fill(max(a, 25), y + 1, z, min(b, 46), y + 1, z + 1, m + "daylight_detector") for z in (23, 27, 31)]
    out += [fill(50, 52, 12, 50, 53, 35, WHITE), fill(19, 51, 12, 19, 51, 35, WHITE), fill(50, -1, 28, 51, 53, 28, BLUE),
            fill(45, 48, 11, 46, 49, 11, m + "gold_block"), label(34.0, 48.0, 11.8, "คณะวิทยาการสารสนเทศ\nFACULTY OF INFORMATICS", 180.0, 2.2)]
    return out
