"""The plugin in a ph and a Ghostty window of our own, behind the other windows: plugins/try.py OUT_FOLDER. Each line says what was looked at."""
import json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "spikes")]
import stage
out = pathlib.Path(sys.argv[1]).resolve(); out.mkdir(parents=True, exist_ok=True)
bad = 0
def check(what, ok, more=""):
    global bad; bad += not ok; print("ok   " if ok else "WRONG", what, more, flush=True)
def until(f, secs=10):
    t = time.time()
    while time.time() - t < secs:
        if f(): return round(time.time() - t, 2)
        time.sleep(0.03)
def ghost(gone=False):
    """The process of our ghost: the one that follows our Ghostty."""
    p = subprocess.run(["pgrep", "-f", f"plugins-data/phamiliar/Mascot --pid {s.gh}$"], capture_output=True, text=True).stdout.split()
    return p[0] if p else None
def box():
    return subprocess.run([stage.tool("winid"), ghost() or "0"], capture_output=True, text=True).stdout.strip()

s = stage.Stage("p", plugin=HERE / "phamiliar")
try:
    data = s.dir / "home/.ph/plugins-data/phamiliar"
    build, text, shell = stage.scene(s)
    check("the window is built by the feed", until(lambda: (data / "Mascot").exists(), 60) is not None)
    time.sleep(3)
    check("no window of ph, no ghost", subprocess.run(["pgrep", "-f", f"{data}/Mascot"], capture_output=True).returncode == 1)
    early = json.loads(s.ph("waiting", "--json") or "[]")
    if early: sys.exit(f"not tried: ph has news of its own, which the ghost would say too: {early[0]['message']}")
    s.window()
    if not s.wid: sys.exit("not tried: Ghostty opened no window within 15 seconds")
    t = until(ghost); check("a window of ph opens, and the ghost comes", t is not None, f"after {t} s")
    time.sleep(1.5); small = box()
    print("     ", s.ph("plugins"))
    s.ph("look", "sidebar=on")
    s.ph("phamiliar", "I am a plugin now."); time.sleep(0.6); words = box()
    check("ph phamiliar WORDS makes a bubble", words and words != small, f"{small} -> {words}")
    film = s.film(f"{s.wid},{box().split()[0]}"); time.sleep(0.5)
    agent = s.ph("new", "--no-focus", "-n", "release", sys.executable, HERE.parent / "spikes/tools/agent.py"); time.sleep(1.5)
    s.ph("send", agent, "blocked may I push the tag v1.2?", "--enter")
    t = until(lambda: (data / "waits.txt").read_text().endswith(" needs you: may I push the tag v1.2?"))
    check("an agent asks, and the ghost says it, before other words", t is not None, f"after {t} s: {(data / 'waits.txt').read_text()}")
    time.sleep(1); check("the entry in the sidebar", json.loads(s.ph("plugins", "--json"))[0]["entry"] == "1 waiting"); waits = box()
    # May the ghost lead there by itself? As its own program would ask, with the variables that ph gave it.
    r = subprocess.run([stage.PH, "focus", agent], env=s.env | {"PH_PLUGIN": "phamiliar"}, capture_output=True, text=True)
    print("      a click on the ghost asks ph for the pane, and ph says:", r.returncode, (r.stderr or r.stdout).strip())
    front = lambda: next((p["pane"] for p in json.loads(s.ph("ls", "--json")) if p.get("focused") or p.get("focus")), None)
    was = front()
    s.hand("\x01G"); time.sleep(1.5)
    pane = next((p for p in json.loads(s.ph("ls", "--json")) if p.get("tab_name") == "popup"), None)
    check("C-a G opens who waits", pane and ": may I push the tag v1.2?" in s.ph("read", pane["pane"]))
    subprocess.run(["screencapture", "-x", "-o", "-l", s.wid, str(out / "popup-view.png")])
    s.hand("\r"); time.sleep(1.2)
    check("Enter there goes to the pane that waits", front() == agent, f"{was} -> {front()}")
    s.ph("send", agent, "working", "--enter"); time.sleep(1.2)
    check("answered: the words of before are there again", (data / "waits.txt").read_text() == "" and box() == words, box())
    s.ph("phamiliar"); time.sleep(0.6); check("ph phamiliar without words: no bubble", box().split()[3:5] == small.split()[3:5], box())
    print("      film frames", s.filmed(film, out / "plugin.mp4"))
    subprocess.run([stage.PH, "needs", "look at the plan"], env=s.env | {"PH_PANE": text}, capture_output=True)
    t = until(lambda: (data / "waits.txt").read_text().endswith(" needs you: look at the plan"), 5); check("ph needs, and the ghost says it", t is not None, f"after {t} s, {(data / 'waits.txt').read_text()!r}")
    subprocess.run([stage.PH, "needs", "--done"], env=s.env | {"PH_PANE": text}, capture_output=True); check("--done, and it is quiet", until(lambda: not (data / "waits.txt").read_text(), 5) is not None)
    s.ph("phamiliar", "--hide"); check("--hide", until(lambda: not ghost(), 4) is not None); s.ph("phamiliar", "--show"); check("--show", until(ghost, 8) is not None)
    time.sleep(1); feed = subprocess.run(["pgrep", "-f", f"{HERE}/phamiliar/feed|home/.ph/plugins/phamiliar/feed"], capture_output=True, text=True).stdout.split()
    feed = [p for p in feed if "python" in subprocess.run(["ps", "-o", "comm=", "-p", p], capture_output=True, text=True).stdout.lower() and str(s.dir) in subprocess.run(["ps", "-o", "args=", "-p", p], capture_output=True, text=True).stdout]
    time.sleep(6); a = [stage.cpu(p) for p in (feed[-1], ghost())]; time.sleep(10); b = [stage.cpu(p) for p in (feed[-1], ghost())]
    print("      at rest: the feed %.1f%%, the ghost %.1f%% of a core" % tuple(10 * (y - x) for x, y in zip(a, b)))
    os.kill(s.gh, 15); g = ghost(); t = until(lambda: subprocess.run(["ps", "-p", g], capture_output=True).returncode, 8)
    check("the window closes, and the ghost goes", t is not None, f"after {t} s")
    (data / "place.txt").write_text("0.25 0.5"); s.window(); t = until(ghost); time.sleep(1)
    w = [float(x) for x in subprocess.run([stage.tool("winid"), str(s.gh)], capture_output=True, text=True).stdout.split()[1:5]]; b = [float(x) for x in box().split()[1:5]]
    at = ((b[0] + 42 - w[0]) / w[2], (b[1] + b[3] - 42 - w[1]) / w[3])
    check("a new window, and it is back at the place it had", t is not None and abs(at[0] - 0.25) < 0.01 and abs(at[1] - 0.5) < 0.01, f"after {t} s, at {at[0]:.2f} {at[1]:.2f}")
    print("     ", json.loads(s.ph("plugins", "--json"))[0])
finally:
    g = ghost(); s.daemon.terminate(); s.daemon.wait(5)
    t = until(lambda: g and subprocess.run(["ps", "-p", g], capture_output=True).returncode, 8)
    check("ph ends, and the ghost and its feed with it", t is not None and subprocess.run(["pgrep", "-f", str(s.dir / "home/.ph/plugins")], capture_output=True).returncode == 1, f"after {t} s")
    s.close()
    print((s.dir / "home/.ph/plugins-data/phamiliar/feed.log").read_text()[-1500:])
print(bad, "wrong"); sys.exit(bool(bad))
