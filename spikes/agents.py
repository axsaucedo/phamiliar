#!/usr/bin/env python3
"""agents.py: the ghost says which agent needs you. It listens to `ph feed`, which tells every change of an agent, and changes nothing in ph.
Run it in any pane beside one of the spikes."""
import json, os, pathlib, subprocess
SAY = pathlib.Path(__file__).resolve().parent / "say"
waits, said = {}, None
feed = subprocess.Popen([os.environ.get("PH_BIN", "ph"), "feed"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
for line in feed.stdout:
    e = json.loads(line)
    if e.get("event") in ("opened", "state"):
        waits.pop(e["pane"], None)
        if e["state"] in ("blocked", "error"): waits[e["pane"]] = f"{e['pane']} needs you: {e.get('message') or e['state']}"
    elif e.get("event") == "closed": waits.pop(e["pane"], None)
    else: continue
    text = list(waits.values())[-1] if waits else ""
    if len(waits) > 1: text += f" (and {len(waits) - 1} more)"
    if text != said: subprocess.run([SAY, text]); said = text
