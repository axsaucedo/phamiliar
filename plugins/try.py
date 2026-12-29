"""The plugin in a ph and a Ghostty window of our own, behind the others: plugins/try.py OUT_FOLDER. Each line says what was looked at.
PH_BIN: a ph whose feeds have `float`. LOOK: the ghostty.conf that names its shader. EXTRA: more settings, such as a theme."""
import json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "spikes")]
os.environ.setdefault("WINDOW_SECS", "150")
import stage
out = pathlib.Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
feed, bad = HERE / "phamiliar/feed", 0
def check(what, ok, more=""):
    global bad; bad += not ok; print("ok   " if ok else "WRONG", what, more, flush=True)

s, mine = stage.Stage("t"), None
data = s.dir / "home/.ph/plugins-data/phamiliar"; data.mkdir(parents=True)
place, log = data / "place.json", data / "feed.log"
def ghost(hurry):
    """The feed itself, as ph starts it, so that its pace can change within one window."""
    global mine
    if mine: mine.terminate(); mine.wait(); time.sleep(0.5)
    mine = hurry and subprocess.Popen([feed], env=s.env | {"PH_BIN": stage.PH, "PH_PLUGIN": "phamiliar", "MASCOT_HURRY": str(hurry)}, stderr=open(log, "a"))
def load(what, secs=15):
    pids = {"ph": s.daemon.pid, "Ghostty": s.gh, **({"the feed": mine.pid} if mine else {})}
    was, t = {n: stage.cpu(p) for n, p in pids.items()}, time.time(); time.sleep(secs)
    print("load ", what + ":", ", ".join(f"{n} {100 * (stage.cpu(p) - was[n]) / (time.time() - t):.1f}%" for n, p in pids.items()), "of a core", flush=True)
try:
    s.ph("phantom", "off")  # or a click that misses, on the φ, would start a real one
    stage.scene(s)
    s.window()
    if not s.wid: sys.exit("not tried: Ghostty opened no window within 15 seconds")
    print("the window is", s.gh, flush=True)
    load("no ghost")
    ghost(0.01); time.sleep(1); load("at rest")
    ghost(100); time.sleep(1)
    for i in range(12): s.shot(out / f"flight-{i:02}.png"); time.sleep(0.1)
    time.sleep(12)  # the first joke comes at once and stands for 8 seconds, and the next one after 15
    load("flying without a pause", 12)
    ghost(0.01); time.sleep(1)
    # It is somewhere: the hand sweeps over the window until the feed has kept where it was let go, on the line between two panes.
    for x, y in [(x, y) for y in range(3, 38, 2) for x in range(3, 130, 4)]:
        s.hand(f"\x1b[<0;{x};{y}M\x1b[<32;{x + 1};{y}M\x1b[<32;66;12M\x1b[<0;66;12m")
        if place.exists(): break
    time.sleep(0.3); s.shot(out / "dropped.png"); time.sleep(1.5); s.shot(out / "rest.png")
    check("dragged and dropped, and its place is kept", place.exists(), place.read_text() if place.exists() else "")
    ghost(15)
    for i in range(25): s.shot(out / f"later-{i:02}.png"); time.sleep(0.7)
    check("ph and the feed have nothing to say against it", not log.read_text(), log.read_text()[-800:])
finally:
    if mine: mine.terminate()
    s.close(); time.sleep(1)
    left = [p for p in (s.daemon.pid, s.gh) if p and subprocess.run(["ps", "-p", str(p)], capture_output=True).returncode == 0]
    check("the daemon and the window are gone", not left, left)
print(bad, "wrong"); sys.exit(bool(bad))
