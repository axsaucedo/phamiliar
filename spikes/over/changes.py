"""The wrapper while all changes under it: a larger and a smaller grid, tabs, a zoom, tmux inside, and an agent that begins to wait.
Each step is looked at in a picture of the window: is the ghost where it should be, whole, and there only once?"""
import json, os, pathlib, shutil, signal, subprocess, sys, time
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "common")]
import draw, stage
TMUX = shutil.which("tmux") or "tmux"  # wherever it is installed
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
bad = 0
def check(what, ok, more=""):
    global bad; bad += not ok; print("ok   " if ok else "WRONG", what, more, flush=True)

with stage.Stage("o", [sys.executable, HERE / "over.py"]) as s:
    build, text, shell = stage.scene(s)
    s.set["MASCOT_LOG"] = str(s.dir / "at.txt")
    s.window()
    def ghosts(im, side):
        """The places where the ghost's two dark eyes stand in its colours: found by comparing with the drawing itself, at a quarter of its size."""
        k = 4 if side > 140 else 2
        small = im.convert("RGB").resize((im.width // k, im.height // k), Image.BOX); px = small.load()
        g = draw.ghost(0, side).resize((side // k, side // k), Image.BOX); gp = g.load()
        pts = [(x, y) for x in range(g.width) for y in range(g.height) if gp[x, y][3] > 250 and max(gp[x, y][:3]) > 150]
        pts = pts[:: max(1, len(pts) // 60)]
        # Its colours: far from grey, blue at least 100. Text is white or grey, and lines are too thin to matter here.
        def like(c): return c[2] > 100 and max(c) - min(c) > 70
        found = []
        for y in range(0, small.height - g.height, 3):
            for x in range(0, small.width - g.width, 3):
                if like(px[x + g.width // 2, y + g.height // 3]) and sum(like(px[x + a, y + b]) for a, b in pts) > 0.9 * len(pts):
                    if not any(abs(x - u) < g.width // 2 and abs(y - v) < g.height // 2 for u, v in found): found.append((x, y))
        return [(x * k, y * k) for x, y in found]
    s.shot(out / "two.png"); two = Image.open(out / "two.png").convert("RGBA"); two.alpha_composite(draw.ghost(6, 165), (300, 900))
    check("this check sees a second ghost that is painted into the picture", len(ghosts(two, 165)) == 2)
    def look(what, name):
        time.sleep(1)
        s.shot(out / f"{name}.png")
        at = [int(x) for x in (s.dir / "at.txt").read_text().split()]
        im = Image.open(out / f"{name}.png"); im.load(); found = ghosts(im, at[2])
        near = len(found) == 1 and abs(found[0][0] - at[0]) < 40 and abs(found[0][1] - at[1]) < 40
        check(what, near, f"one ghost, at {found}, of {at[2]} pixels" if near else f"it should be at {at}, seen at {found}")
        return at
    s.say.write_text("I stay with the window.")
    a = look("at first", "c1-first")
    conf = s.dir / "ghostty.conf"; was = conf.read_text()
    for size, name, what in ((19, "c2-large", "larger letters, so fewer cells"), (9, "c3-small", "smaller letters, so more cells"), (13, "c4-back", "back to the size of before")):
        conf.write_text(was.replace("font-size = 13", f"font-size = {size}")); os.kill(s.gh, signal.SIGUSR2); time.sleep(1.5)
        b = look(what, name); print("      the grid has now", b[3], "by", b[4], "cells")
    check("back at its old place", abs(a[0] - b[0]) < 4 and abs(a[1] - b[1]) < 4, f"{a[:2]} and {b[:2]}")
    new = s.ph("new", "-n", "other"); s.ph("focus", new); look("another tab", "c5-tab")
    s.ph("focus", shell); look("and back", "c6-tab-back")
    s.drag((a[0] + 110, a[1] + 90), (a[0] - 90, a[1] - 110)); s.ph("zoom", text); s.ph("focus", text); look("a pane zoomed, the ghost inside of it", "c7-zoom"); s.ph("zoom", text, "--off")
    (s.dir / "tmux.conf").write_text("set -g status-right ''\n")
    t = s.ph("new", "-n", "tmux", TMUX, "-L", "mascot-spike", "-f", s.dir / "tmux.conf", "new", "seq 1 90; exec cat"); s.ph("focus", t); look("tmux in a pane", "c8-tmux")
    subprocess.run([TMUX, "-L", "mascot-spike", "split-window", "-h", "while :; do date; sleep 0.2; done"], capture_output=True); look("tmux splits and prints", "c9-tmux-split")
    subprocess.run([TMUX, "-L", "mascot-spike", "kill-server"], capture_output=True)
    s.ph("close", t)
    f = s.ph("new", "--right", shell, "-n", "flood", "/bin/sh", "-c", "while :; do seq 1 100000; done"); time.sleep(2); look("a pane that prints without end", "c9-flood"); s.ph("close", f)
    # An agent that ph knows as one, and ph's own feed of news.
    s.ph("focus", shell); s.say.write_text(""); time.sleep(0.5)
    hear = subprocess.Popen([sys.executable, HERE.parent / "agents.py"], env=s.env | {"PH_BIN": stage.PH})
    try:
        agent = s.ph("new", "--no-focus", "-n", "release", sys.executable, HERE.parent / "tools/agent.py"); time.sleep(1.5)
        check("silent while it works", (s.dir / "at.txt").read_text().split()[5] == "0")
        film = s.film(); time.sleep(0.6)
        t0 = time.time(); s.ph("send", agent, "blocked may I push the tag v1.2?", "--enter")
        while not s.say.read_text() and time.time() - t0 < 5: time.sleep(0.01)
        check("it asks, and the ghost says so", s.say.read_text() == "release needs you: may I push the tag v1.2?", f"{s.say.read_text()!r}, after {time.time() - t0:.2f} s")
        state = next(p for p in json.loads(s.ph("ls", "--json")) if p["pane"] == agent)
        check("ph itself has it as blocked", state["state"] == "blocked", str({k: state[k] for k in ("state", "kind", "message", "program")}))
        look("the ghost with the question", "c10-agent"); time.sleep(1)
        s.ph("send", agent, "working", "--enter"); time.sleep(1.2)
        check("answered, and no bubble is shown", (s.dir / "at.txt").read_text().split()[5] == "0"); s.shot(out / "c11-quiet.png")
        s.filmed(film, out / "agent.mp4")
    finally: hear.terminate()
print(bad, "wrong"); sys.exit(bool(bad))
