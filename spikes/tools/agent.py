"""An agent as ph sees one, without a model: it reports its state with OSC 7501, as the hooks of Claude Code do in its pane.
A line typed into it is what it reports: working | blocked WORDS | done | quit"""
import base64, sys
def report(state, words=""):
    more = ":kind=permission:msg=" + base64.b64encode(words.encode()).decode() if words else ""
    sys.stdout.write(f"\x1b]7501;state={state}:app=demo{more}\x1b\\{state} {words}\r\n"); sys.stdout.flush()
report("working")
for line in sys.stdin:
    state, _, words = line.strip().partition(" ")
    if state == "quit": break
    if state: report(state, words)
report("clear")
