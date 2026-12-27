#!/usr/bin/env python3
"""Draws docs/film.svg: the commands of the plugin and what they really print, in a ph of our own that nobody sees.
It opens no window, so the ghost's own window is not in it: docs/pictures/window.gif shows that. Run it from anywhere: python3 docs/film.py
Each screen is what the command printed. Only the path of the clone is cut from it. ph read gives the text of a pane, so the picture of the ghost in the list of who waits is not in it."""
import html, json, pathlib, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "spikes"))
sys.dont_write_bytecode = True
import stage

COLS, ROWS, W, H = 84, 12, 8.4, 19
INK, DIM, PINK, BLUE = "#f1eaff", "#8a7fa8", "#ff5e87", "#00b0ff"
shots, screen = [], []


def until(f, secs=90):
    t = time.time()
    while time.time() - t < secs:
        if f(): return True
        time.sleep(0.1)
    sys.exit("the film waited too long for: " + f.__doc__)


def shot(label, seconds):
    shots.append((list(screen[-ROWS:]), label, seconds))


def run(label, shown, *argv, read=None, seconds=2.2):
    """Types a command, runs it, and keeps the screen with what it printed."""
    screen.append(("$ " + shown, PINK)); shot(label, 0.9)
    out = read() if read else s.ph(*argv)
    out = out.replace(str(s.dir / "home/.ph"), "~/.ph").replace(str(ROOT) + "/", "")
    screen.extend((line.rstrip()[:COLS], INK) for line in out.splitlines())
    shot(label, seconds)
    return out.strip()


s = stage.Stage("film", plugin=ROOT / "plugins/phamiliar")
try:
    data = s.dir / "home/.ph/plugins-data/phamiliar"
    entry = lambda: json.loads(s.ph("plugins", "--json"))[0]["entry"]
    def quiet(): "the feed to say quiet"; return entry() == "quiet"
    def one(): "the feed to say 1 waiting"; return entry() == "1 waiting"
    until(quiet)
    run("ph knows the plugin, and nobody waits", "ph plugins", "plugins")
    run("any program fills the bubble", 'ph phamiliar "I can hear you"', "phamiliar", "I can hear you", seconds=0.6)
    run("any program fills the bubble", "cat ~/.ph/plugins-data/phamiliar/say.txt", read=lambda: (data / "say.txt").read_text())
    agent = [sys.executable, str(ROOT / "spikes/tools/agent.py")]
    pane = run("a stand-in for an agent starts", "ph new --no-focus -n release python3 spikes/tools/agent.py", "new", "--no-focus", "-n", "release", *agent, seconds=1.2)
    time.sleep(1.5)
    run("and it asks for something", f'ph send {pane} "blocked may I push the tag v1.2?" --enter', "send", pane, "blocked may I push the tag v1.2?", "--enter", seconds=0.8)
    until(one)
    screen.clear()
    run("ph shows it beside the plugin", "ph plugins", "plugins")
    run("and the ghost says who waits", "cat ~/.ph/plugins-data/phamiliar/waits.txt", read=lambda: (data / "waits.txt").read_text())
    run("C-a G opens the list of who waits", 'ph press "C-a G"', "press", "C-a G", seconds=0.8)
    view = lambda: next((p["pane"] for p in json.loads(s.ph("ls", "--json")) if p.get("tab_name") == "popup"), None)
    def listed(): "the list to open"; return view() and "push the tag" in s.ph("read", view())
    until(listed)
    v = view()
    screen.clear()
    run("C-a G opens the list of who waits", f"ph read {v}", "read", v, seconds=3.5)
    run("Enter goes to the pane that waits", f"ph send {v} --key Enter", "send", v, "--key", "Enter", seconds=0.8)
    front = lambda: next((p for p in json.loads(s.ph("ls", "--json")) if p.get("focused")), {})
    def there(): "the pane that waits to come to the front"; return front().get("pane") == pane
    until(there)
    screen.clear()
    run("Enter goes to the pane that waits", "ph ls --json | jq -r '.[] | select(.focused) | .pane'", read=lambda: front().get("pane", ""))
    run("it is answered", f"ph send {pane} working --enter", "send", pane, "working", "--enter", seconds=0.8)
    until(quiet)
    run("and the ghost is quiet again", "ph plugins", "plugins", seconds=3)
finally:
    s.close()

total, at = sum(x[2] for x in shots), 0
wide, high = round(COLS * W) + 40, ROWS * H + 62
out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="14">' % (wide, high, wide),
       '<rect width="%d" height="%d" rx="10" fill="#0d0718"/><rect x="10" y="10" width="%d" height="%d" rx="6" fill="#06030c" stroke="#3a2a5c"/>' % (wide, high, wide - 20, ROWS * H + 14)]
for n, (lines, label, seconds) in enumerate(shots):
    a, b = at / total, (at + seconds) / total; at += seconds; last = n == len(shots) - 1
    values, times = ("visible;hidden", "0;%.4f" % b) if n == 0 else ("hidden;visible", "0;%.4f" % a) if last else ("hidden;visible;hidden", "0;%.4f;%.4f" % (a, b))
    # Without animation the last screen stays.
    out.append('<g visibility="%s"><animate attributeName="visibility" values="%s" keyTimes="%s" dur="%.2fs" calcMode="discrete" repeatCount="indefinite"/>' % ("visible" if last else "hidden", values, times, total))
    out.extend('<text x="20" y="%d" fill="%s" xml:space="preserve">%s</text>' % (32 + y * H, colour, html.escape(text)) for y, (text, colour) in enumerate(lines) if text)
    out.append('<text x="20" y="%d" fill="%s">%s</text></g>' % (high - 16, BLUE, html.escape(label)))
(ROOT / "docs/film.svg").write_text("".join(out) + "</svg>\n")
print("docs/film.svg:", len(shots), "screens,", round(total), "seconds")
