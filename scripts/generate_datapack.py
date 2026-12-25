"""
Generate the Minecraft Java 1.21+ datapack (world/datapacks/if_buu_1to1).

The building itself lives in building.py, drawn on the measured 51 x 36 m column grid.
This file adds the site, the campus surroundings, the lift menu and the wrapper functions.
World axes: +X east (Fueang Fa Road), -Z north, street surface at y = -1.
"""

import json
import math
from pathlib import Path

import building
from building import LEVEL, OY, world

BASE_DIR = Path(__file__).resolve().parent.parent
DP_ROOT = BASE_DIR / "world" / "datapacks" / "if_buu_1to1"
FUNC_DIR = DP_ROOT / "data" / "if_buu" / "function"
PARTS = ("02_structure", "03_core", "04_interiors", "05_tower", "06_podium", "07_roof")
TAGS_FUNC_DIR = DP_ROOT / "data" / "minecraft" / "tags" / "function"


def fill(x1: int, y1: int, z1: int, x2: int, y2: int, z2: int, block: str, mode: str = "") -> str:
    xa, xb = min(x1, x2), max(x1, x2)
    ya, yb = min(y1, y2), max(y1, y2)
    za, zb = min(z1, z2), max(z1, z2)
    suffix = f" {mode}" if mode else ""
    return f"fill ~{xa} ~{ya} ~{za} ~{xb} ~{yb} ~{zb} {block}{suffix}"


def setblock(x: int, y: int, z: int, block: str) -> str:
    return f"setblock ~{x} ~{y} ~{z} {block}"


def write_func(name: str, lines: list[str]) -> Path:
    FUNC_DIR.mkdir(parents=True, exist_ok=True)
    path = FUNC_DIR / f"{name}.mcfunction"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def car(x0: int, z0: int, color: str, along_x: bool = True, y0: int = 0) -> list[str]:
    """Simple 4x2 block car prop (body + tinted cabin)."""
    if along_x:
        return [fill(x0, y0, z0, x0 + 3, y0, z0 + 1, f"minecraft:{color}_concrete"),
                fill(x0 + 1, y0 + 1, z0, x0 + 2, y0 + 1, z0 + 1, "minecraft:black_stained_glass")]
    return [fill(x0, y0, z0, x0 + 1, y0, z0 + 3, f"minecraft:{color}_concrete"),
            fill(x0, y0 + 1, z0 + 1, x0 + 1, y0 + 1, z0 + 2, "minecraft:black_stained_glass")]


def moto(x: int, z: int, y0: int = 0, seat: str = "blue") -> list[str]:
    """Motorcycle prop: dark frame + coloured seat."""
    return [setblock(x, y0, z, "minecraft:polished_blackstone_wall"),
            setblock(x, y0 + 1, z, f"minecraft:{seat}_carpet")]


def arrow_x(x: int, y: int, z: int, direction: int, block: str = "minecraft:white_concrete") -> list[str]:
    """Painted road arrow along X. direction=-1 points West, +1 points East."""
    tip = x if direction < 0 else x + 3
    return [fill(x, y, z, x + 3, y, z, block),
            setblock(tip - direction, y, z - 1, block),
            setblock(tip - direction, y, z + 1, block)]


def gen_site_and_road() -> list[str]:
    """One-way loop from the 2568 evacuation plan: in on the north side, round the back, out on the south."""
    asphalt, line, paving = "minecraft:gray_concrete", "minecraft:white_concrete", "minecraft:light_gray_concrete"
    stone, half, wall = "minecraft:smooth_stone", "minecraft:smooth_stone_slab", "minecraft:light_gray_concrete"
    leaves = "minecraft:oak_leaves[persistent=true]"
    return [
        "# 01 - Site: Fueang Fa Rd (east), one-way loop, covered drop-off, motorcycle lots",
        fill(-56, -1, -50, 46, -1, 34, "minecraft:grass_block"),
        # Fueang Fa Road
        fill(33, -1, -50, 43, -1, 34, asphalt),
        *[fill(38, -1, z, 38, -1, min(z + 3, 34), "minecraft:yellow_concrete") for z in range(-50, 35, 8)],
        fill(33, -1, -50, 33, -1, 34, line), fill(43, -1, -50, 43, -1, 34, line),
        *[fill(34, -1, z, 42, -1, z + 1, line) for z in range(-43, -36, 3)],
        fill(30, -1, -50, 32, -1, 34, "minecraft:bricks"), fill(26, -1, -24, 29, -1, 19, paving),
        *[fill(32, -1, z, 32, -1, z + 1, "minecraft:red_concrete") for z in range(-8, 18, 4)],
        *[fill(31, 0, z, 31, 2, z, "minecraft:oak_log") for z in (-44, -36, 13, 30)],
        *[fill(30, 3, z - 1, 32, 4, z + 1, leaves) for z in (-44, -36, 13, 30)],
        *[fill(31, 0, z, 31, 5, z, "minecraft:iron_bars") for z in (-19, -8, 22)],
        *[setblock(31, 6, z, "minecraft:sea_lantern") for z in (-19, -8, 22)],
        # planters and motorcycles beside the steps (site photo 20904)
        fill(28, 0, -5, 29, 0, -1, "minecraft:brick_slab"), *[setblock(28, 0, z, "minecraft:flowering_azalea") for z in (-5, -3, -1)],
        *[c for z in range(7, 18, 2) for c in moto(27, z)],
        # loop road
        fill(-33, -1, -31, 32, -1, -23, asphalt), fill(-33, -1, -31, -27, -1, 26, asphalt), fill(-33, -1, 20, 32, -1, 26, asphalt),
        fill(-26, -1, -22, -26, -1, 19, paving), fill(-26, -1, 19, 25, -1, 19, paving),
        fill(-32, -1, -30, 32, -1, -30, line), *arrow_x(20, -1, -26, -1), *arrow_x(-14, -1, -26, -1), *arrow_x(-10, -1, 23, 1), *arrow_x(16, -1, 23, 1),
        fill(-30, -1, -4, -30, -1, -1, line), setblock(-31, -1, -2, line), setblock(-29, -1, -2, line),
        # north boundary wall with motorcycles, planted island in front of the colonnade
        fill(-33, 0, -33, 29, 1, -33, wall), fill(-33, -1, -32, 32, -1, -32, asphalt), *[c for x in range(4, 28, 2) for c in moto(x, -32, seat="red")],
        fill(6, 0, -22, 24, 0, -19, "minecraft:grass_block"),
        *[setblock(x, 1, z, "minecraft:flowering_azalea") for x in (8, 12, 16, 20) for z in (-21, -19)], *[fill(x, 1, -20, x, 2, -20, "minecraft:flowering_azalea_leaves[persistent=true]") for x in (10, 18)],
        # drop-off drive: up from the loop on the north, down to the road on the east
        fill(-2, 0, -18, 4, 0, -18, stone), fill(-2, 1, -18, 4, 1, -18, half), fill(-2, 0, -20, 4, 0, -19, stone), fill(-2, 0, -22, 4, 0, -21, half),
        fill(26, 0, -17, 27, 0, -10, stone), fill(26, 1, -17, 27, 1, -10, half), fill(28, 0, -17, 29, 0, -10, stone), fill(30, 0, -17, 31, 0, -10, half),
        fill(-10, 0, -20, -3, 0, -18, wall), *arrow_x(6, 1, -14, 1, "minecraft:yellow_concrete"),
        *car(14, -16, "white", y0=2), *car(8, -12, "gray", y0=2),
        # raised service ramp along the south wall (VR tour, FrontLeft)
        fill(7, 0, 18, 21, 1, 19, wall), fill(3, 0, 18, 6, 0, 19, wall), fill(5, 1, 18, 6, 1, 19, half), fill(1, 0, 18, 2, 0, 19, half), fill(3, 2, 19, 21, 2, 19, "minecraft:iron_bars"),
        fill(-33, 0, 27, 29, 0, 27, "minecraft:iron_bars"),
        # motorcycle lot and assembly point behind the building (west)
        fill(-54, -1, -20, -35, -1, 22, asphalt), *[fill(-53, -1, z, -37, -1, z, line) for z in range(-18, 22, 8)],
        *[c for z in range(-16, 20, 8) for x in range(-52, -37, 2) for c in moto(x, z, seat="red" if x % 4 else "blue")],
        fill(-41, -1, -24, -35, -1, -21, "minecraft:green_concrete"),
        *[fill(x, 0, 24, x, 3, 24, "minecraft:oak_log") for x in (-50, -42)], *[fill(x - 2, 4, 22, x + 2, 5, 26, leaves) for x in (-50, -42)],
        setblock(31, -1, 5, "minecraft:sea_lantern"), setblock(31, 0, 5, "minecraft:light_gray_carpet"),
    ]


def gen_campus_context() -> list[str]:
    cmds = [
        "# 09 - v3.1 True Campus Surroundings (Science CL + Circular Pond East across Fueang Fa Rd, Yellow Bldg NE, 6F Bldg South)",
        # 1) East Across Fueang Fa Rd (X = +44..+80): Science CL Gray Skylight Building + Circular Pond!
        fill(44, -1, -36, 80, -1, 36, "minecraft:grass_block"),
        fill(44, -1, -28, 48, -1, 28, "minecraft:light_gray_concrete"),
        # Circular Pond in front of Science CL (X=+52, Z=+14, matches tile_19_409126_242626.jpg & 5426_View-2-1.jpg!)
    ]
    for dx in range(-9, 10):
        for dz in range(-9, 10):
            r = math.hypot(dx, dz)
            px, pz = 52 + dx, 14 + dz
            if r <= 6.0:
                cmds.append(setblock(px, -1, pz, "minecraft:water"))
            elif r <= 8.0:
                cmds.append(setblock(px, 0, pz, "minecraft:smooth_quartz_slab"))
                cmds.append(setblock(px, -1, pz, "minecraft:smooth_quartz"))

    # Science CL Gray Building with 5 skylight bays (East across road, X=+58..+78, Z=-6..+26)
    cmds.extend([
        fill(58, 0, -6, 78, 16, 26, "minecraft:light_gray_concrete", "hollow"),
        *[fill(59, 17, z, 77, 17, z + 2, "minecraft:light_blue_stained_glass") for z in (-3, 3, 9, 15, 21)],
        fill(58, 17, -6, 78, 17, 26, "minecraft:gray_concrete", "keep"),
        # Yellow Science / Computer Center Building across Fueang Fa Rd to North-East (X=+49..+70, Z=-34..-10)
        fill(49, 0, -34, 70, 16, -10, "minecraft:smooth_sandstone", "hollow"),
        *[fill(49, y, -31, 49, y + 1, -13, "minecraft:black_stained_glass") for y in (3, 8, 12)],
        fill(48, 17, -35, 71, 17, -9, "minecraft:gray_concrete"),
        # White & Teal Curved Building front facing road at X=+48..+56, Z=-8..+4 (seen in Front.jpg!)
        fill(48, 0, -8, 57, 14, 4, "minecraft:white_concrete", "hollow"),
        fill(47, 15, -9, 58, 15, 5, "minecraft:cyan_concrete"),
    ])

    # 2) South Adjacent 6-Storey Gray/Blue Building (Z = +34..+54, X = -22..+24)
    cmds.extend([
        fill(-22, -1, 34, 24, -1, 54, "minecraft:light_gray_concrete"),
        fill(-22, 0, 34, 24, 24, 54, "minecraft:light_gray_concrete", "hollow"),
        fill(-4, 1, 34, 6, 23, 34, "minecraft:light_blue_concrete"),
        *[fill(x, y, 34, x + 2, y + 1, 34, "minecraft:black_stained_glass") for y in (4, 9, 14, 19) for x in range(-18, 20, 8)],
        fill(-23, 25, 33, 25, 25, 55, "minecraft:gray_concrete"),
    ])
    return cmds


def gen_interactive_openhouse() -> dict[str, list[str]]:
    init_cmds = [
        "# Setup Open House /trigger elevator scoreboard and spawn origin marker",
        "scoreboard objectives add if_floor trigger",
        "kill @e[type=minecraft:marker,tag=if_buu_origin]",
        'summon minecraft:marker ~0 ~0 ~0 {Tags:["if_buu_origin"]}',
        "scoreboard players enable @a if_floor",
    ]

    menu_lines = [
        'tellraw @s [{"text":"\\n=== ลิฟต์อาคารคณะวิทยาการสารสนเทศ (IF-BUU 1:1 v4.0) ===","color":"aqua","bold":true}]',
        'tellraw @s [{"text":"พิมพ์ /trigger if_floor set <เลขชั้น> หรือคลิกชั้นที่ต้องการ (แปลนจริงครบ 1F-11F!):","color":"gray"}]',
    ]

    tick_cmds = [
        "scoreboard players enable @a if_floor",
    ]

    floor_num_map = [(n, code, LEVEL[code] + OY, desc) for n, code, desc in (
        (0, "B1", "ลานจอดรถใต้ดิน"),
        (1, "1F", "โถงกิจกรรม / สโมสรนิสิต IF-109"),
        (2, "2F", "ห้องสมุด IF-208 / สำนักงาน IF-210, 211 / ผู้บริหาร"),
        (3, "3F", "ห้องคอมฯ IF-3C01..04 / ห้องบรรยาย IF-3M210"),
        (4, "4F", "ห้องคอมฯ IF-4C01..04 / ห้องบรรยาย IF-4M210"),
        (5, "5F", "ห้องเรียน IF-5T01..05 / ห้องบรรยาย IF-5M210"),
        (6, "6F", "ห้องเรียน IF-6T01..05"),
        (7, "7F", "★ DMI Lab / FabLab / Creative Co-Working"),
        (8, "8F", "ห้องปฏิบัติการวิจัย / Eastern Software Park"),
        (9, "9F", "ห้องพักอาจารย์"),
        (10, "10F", "ห้องประชุม IF-10M32 / 10M56 / 10M60"),
        (11, "11F", "ห้องอเนกประสงค์ IF-11M280"),
    )]

    # Lift lobby, one step in front of the cars, facing north to the corridor
    el_x, _, el_z = world(15, 0, 28)

    for num, code, y_fl, desc in floor_num_map:
        tp_y = y_fl + 1
        score_val = 99 if num == 0 else num
        color = "green" if num == 7 else "gold"
        menu_lines.append(
            f'tellraw @s [{{"text":"[{code}] ","color":"{color}","bold":true,'
            f'"click_event":{{"action":"run_command","command":"/trigger if_floor set {score_val}"}}}},'
            f'{{"text":"{desc}","color":"white"}}]'
        )
        tick_cmds.append(
            f"execute as @a[scores={{if_floor={score_val}}}] at @e[type=minecraft:marker,tag=if_buu_origin,limit=1] "
            f"run tp @s ~{el_x} ~{tp_y} ~{el_z} 180 0"
        )
        tick_cmds.append(
            f'execute as @a[scores={{if_floor={score_val}}}] run title @s actionbar '
            f'{{"text":"ชั้น {code} — {desc}","color":"aqua"}}'
        )
        tick_cmds.append(f"scoreboard players reset @a[scores={{if_floor={score_val}}}] if_floor")

    guide_cmds = [
        "function if_buu:elevator_menu",
        'tellraw @s [{"text":"[7F Innovation Hub] ","color":"green","bold":true,'
        '"click_event":{"action":"run_command","command":"/trigger if_floor set 7"}},'
        '{"text":"กดเพื่อวาร์ปไปยังชั้น 7 โซนจัดแสดง BUU Open House 2026!","color":"gray"}]',
    ]

    return {
        "init_openhouse": init_cmds,
        "elevator_menu": menu_lines,
        "elevator_tick": tick_cmds,
        "give_guide": guide_cmds,
    }


def main():
    DP_ROOT.mkdir(parents=True, exist_ok=True)
    FUNC_DIR.mkdir(parents=True, exist_ok=True)
    TAGS_FUNC_DIR.mkdir(parents=True, exist_ok=True)
    for old in FUNC_DIR.glob("*.mcfunction"):
        old.unlink()

    pack_meta = {
        "pack": {
            "pack_format": 48,
            "supported_formats": {"min_inclusive": 26, "max_inclusive": 120},
            "min_format": 26,
            "max_format": 120,
            "description": "IF-BUU 1:1 Craft v4.0 — measured 51 x 36 m column grid",
        }
    }
    (DP_ROOT / "pack.mcmeta").write_text(json.dumps(pack_meta, indent=2), encoding="utf-8")

    write_func("01_site_road", gen_site_and_road())
    for name in PARTS:
        write_func(name, getattr(building, name.split("_", 1)[1])())
    write_func("09_campus_context", gen_campus_context())

    interactive = gen_interactive_openhouse()
    for fname, flines in interactive.items():
        write_func(fname, flines)

    (TAGS_FUNC_DIR / "tick.json").write_text(json.dumps({"values": ["if_buu:elevator_tick"]}, indent=2), encoding="utf-8")
    (TAGS_FUNC_DIR / "load.json").write_text(json.dumps({"values": ["if_buu:init_openhouse"]}, indent=2), encoding="utf-8")

    clear_cmds = ["# Clear 1:1 building + surrounding campus context before rebuilding"]
    for y_start, y_end in [(-6, 4), (5, 15), (16, 26), (27, 37), (38, 48), (49, 59), (60, 68)]:
        for x_start, x_end in [(-60, -30), (-29, 0), (1, 35), (36, 82)]:
            for z_start, z_end in [(-54, -20), (-19, 18), (19, 58)]:
                clear_cmds.append(fill(x_start, y_start, z_start, x_end, y_end, z_end, "minecraft:air"))
    clear_cmds.append("kill @e[type=minecraft:marker,tag=if_buu_origin]")
    clear_cmds.append("kill @e[type=minecraft:text_display,tag=if_buu_label]")
    clear_cmds.append('tellraw @a {"text":"[IF-BUU 1:1 v4.0] Cleared building & campus zone.","color":"yellow"}')
    write_func("clear_area", clear_cmds)

    write_func(
        "build_all",
        [
            "kill @e[type=minecraft:text_display,tag=if_buu_label]",
            "function if_buu:01_site_road",
            *[f"function if_buu:{n}" for n in PARTS],
            "function if_buu:09_campus_context",
            "function if_buu:init_openhouse",
            'tellraw @a {"text":"[IF-BUU 1:1 v4.0] Built complete 1F-11F Faculty of Informatics 1:1!","color":"aqua"}',
        ],
    )

    print(f"Generated v4.0 Complete Datapack -> {DP_ROOT}")
    for f in sorted(FUNC_DIR.glob("*.mcfunction")):
        line_count = len(f.read_text(encoding="utf-8").splitlines())
        print(f"  - if_buu:{f.stem} ({line_count} lines)")


if __name__ == "__main__":
    main()
