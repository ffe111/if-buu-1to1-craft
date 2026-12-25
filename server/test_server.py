import queue
import re
import subprocess
import sys
import threading
import time
from pathlib import Path
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from building import LEVEL, world

SERVER_DIR = Path(__file__).resolve().parent


def reader_thread(pipe, q: queue.Queue):
    for line in iter(pipe.readline, ""):
        q.put(line.rstrip("\r\n"))
    pipe.close()


def main():
    cmd = ["java", "-Xms1G", "-Xmx3G", "-XX:+UseG1GC", "-jar", "paper.jar", "--nogui"]
    print("Starting PaperMC 1.21.11 headless test...")
    proc = subprocess.Popen(
        cmd,
        cwd=str(SERVER_DIR),
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
    )

    q: queue.Queue[str] = queue.Queue()
    t = threading.Thread(target=reader_thread, args=(proc.stdout, q), daemon=True)
    t.start()

    lines = []
    ready = False
    commands_sent = False
    bluemap_checked = False
    stop_sent = False
    start = time.time()
    ready_time = 0.0
    expected = 0
    timeout = 120

    def check(x: int, y: int, z: int, block: str) -> str:
        """Block test at plan coordinates (metres on the 51 x 36 grid)."""
        return "execute if block {} {} {} minecraft:{}".format(*world(x, y, z), block)

    def send(c: str):
        print(f">>> {c}")
        proc.stdin.write(c + "\n")
        proc.stdin.flush()

    while True:
        if time.time() - start > timeout:
            print("TIMEOUT waiting for server!")
            send("stop")
            break
        try:
            s = q.get(timeout=0.5)
            lines.append(s)
            print(s)
        except queue.Empty:
            if proc.poll() is not None:
                break
            s = ""

        if not ready and "Done (" in s and "For help, type" in s:
            ready = True
            ready_time = time.time()
            print("\n=== Server Ready! Running integration checks ===")
            send("plugins")
            send("datapack list")
            send("setworldspawn 31 0 5")
            send("forceload add -64 -56 84 60")
            send("execute positioned 0 0 0 run function if_buu:build_all")
            send(check(63, -2, 18, "yellow_concrete"))
            send(check(30, 54, 23, "daylight_detector"))
            send(check(51, 30, 28, "blue_concrete"))
            send(check(6, LEVEL["2F"], 8, "green_wool"))
            send(check(4, LEVEL["2F"] + 1, 16, "bookshelf"))
            send(check(28, LEVEL["3F"] + 1, 4, "warped_stairs"))
            send(check(27, LEVEL["7F"], 16, "cyan_wool"))
            send(check(43, LEVEL["7F"] + 2, 31, "lightning_rod"))
            send(check(26, LEVEL["8F"] + 1, 17, "quartz_slab"))
            send(check(12, LEVEL["11F"] + 1, 14, "red_concrete"))
            send(check(77, -2, 32, "water"))
            send(check(55, 16, 35, "smooth_stone"))
            send("execute if entity @e[type=minecraft:text_display,tag=if_buu_label]")
            # every room sign survived placement, and every lift landing is standable
            funcs = SERVER_DIR.parent / "world/datapacks/if_buu_1to1/data/if_buu/function"
            signs = set()
            for f in funcs.glob("0*.mcfunction"):
                for row in f.read_text(encoding="utf-8").splitlines():
                    hit = re.match(r"setblock ~(-?\d+) ~(-?\d+) ~(-?\d+) minecraft:oak_wall_sign", row)
                    if hit:
                        signs.add(hit.groups())
            for pos in sorted(signs):
                send("execute if block {} {} {} minecraft:oak_wall_sign".format(*pos))
            for fid, level in LEVEL.items():
                if fid == "RF":
                    continue
                send(check(15, level + 1, 28, "air"))
                send(check(15, level + 2, 28, "air"))
                send("execute unless block {} {} {} minecraft:air".format(*world(15, level, 28)))
            expected = 13 + len(signs) + 3 * (len(LEVEL) - 1)
            send("scoreboard objectives list")
            send("save-all")
            commands_sent = True

        if commands_sent and not bluemap_checked and ("WebServer started" in s or "Loaded!" in s or time.time() - ready_time > 15):
            bluemap_checked = True
            try:
                with urlopen("http://127.0.0.1:8100/", timeout=5) as r:
                    print(f"[HTTP CHECK] BlueMap Web UI http://127.0.0.1:8100/ -> HTTP {r.status}")
            except Exception as exc:
                print(f"[HTTP CHECK] BlueMap Web UI check: {exc}")
            send("bluemap")

        if bluemap_checked and not stop_sent and (time.time() - ready_time > 25):
            stop_sent = True
            send("save-all")
            send("stop")

    rc = proc.wait(timeout=30)
    print(f"\nServer exited with code {rc}")

    errors = [l for l in lines if "ERROR" in l or "Test failed" in l]
    passed = sum(1 for l in lines if "Test passed" in l)
    print(f"Summary: block_tests_passed={passed}/{expected}, errors={len(errors)}")
    for e in errors[:10]:
        print("  ERR:", e)
    sys.exit(0 if (rc == 0 and passed == expected and len(errors) == 0) else 1)


if __name__ == "__main__":
    main()
