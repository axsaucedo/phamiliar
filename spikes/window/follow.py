"""Does the window follow one that moves, shrinks and goes away? Prints both boxes: number x y width height."""
import os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import stage
subprocess.run([stage.tool("winid"), "1"]); subprocess.run([str(HERE / "run"), "--build"])
w = subprocess.Popen([stage.tool("walker")])
m = subprocess.Popen([str(HERE / "run"), "--pid", str(w.pid)], env=os.environ | {"MASCOT_SAY": str(stage.ROOT / "tmp/follow.txt")})
box = lambda p: subprocess.run([stage.tool("winid"), str(p.pid)], capture_output=True, text=True).stdout.split("\n")[0]
for what, wait in (("at first", 1.4), ("it moved", 1.8), ("it shrank", 2), ("it went away", 1.8)):
    time.sleep(wait)
    print(f"{what}: its box {box(w)} | the ghost {box(m)}")
m.terminate(); w.wait()
