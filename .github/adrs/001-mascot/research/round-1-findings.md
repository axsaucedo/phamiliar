# Round 1: five routes, tried in a real window

All of it ran on 2026-12-26 in Ghostty 1.4.0 with ph's own shader, a ph daemon of its own and made-up panes. The windows stood behind the owner's and were closed by process id. The hand was a program: it sent the reports that a terminal sends for a mouse, or, for the macOS window, events inside the app.

## What held

- **A picture over text works through ph's client.** A wrapper between Ghostty and ph adds the ghost between two whole sequences, with a z above the text. Dragged by (-670, -480) pixels it landed at exactly that place. A click on it left ph's focus alone, one beside it and one on its clear corner went to the pane under it.
- **It survived** a popup, a zoom, a new tab, tmux inside of ph and the way back.
- **A macOS window needs no permission** to find Ghostty and follow it. It followed a window of ours that moved, shrank and hid. The app in front stayed the same.
- **ph's feed is enough to make it speak.** A row that was blocked with a question put that question in the bubble, and closing the row emptied the file behind it. Round 2 found that the bubble itself stayed, and mended it.

## What broke, and what we know now

- **The ghost blinked once a second.** The terminal keeps the pictures of its two screens apart. One frame was sent before ph went to the second screen and was lost there. All frames are now sent again after that switch. In a film of 336 frames it was never missing.
- **ph's shader paints over what floats.** It draws the gap between panes itself, and blurs all behind a popup. With one line more in a copy of both files, which returns the plain picture in a fixed box, the ghost is whole. In that box ph's plain grey border characters show, so a box alone is not good enough.
- **A macOS window takes the clicks on its clear corners too.** The research found sources that disagree. AppKit's own hit test named our window for a clear pixel. So the window lets the mouse through while the pointer is on nothing of ours, which it looks at ten times a second. After that the test named Ghostty for the corner.
- **Inside a pane** ph answers a floating picture with `EINVAL`. Pictures by placeholder characters work, and take the place of the text.
- **A drag that leaves its pane never ends for the program,** since ph sends the release elsewhere. e2d then went on drawing: 7.8% of a core for itself and 44% for Ghostty. This is already in e2d's feedback for ph.
- **A popup** took the letters typed while it was open, refused a second one, and cannot be moved.

## Numbers

| | At rest | Ghost moving |
|---|---|---|
| Ghostty, two quiet panes, no mascot | 0.0% of a core | |
| Ghostty, the same with the wrapper | 0.0% | 2.9% |
| the wrapper itself, a pane printing twice a second | 0.4% | 1.0 to 2.0% |
| the macOS window itself, 58 to 61 MB | 0.8 to 1.2% | 2.0 to 3.2% |
| e2d itself, 40 MB | 0.2% | 1.4% |

Each is one measurement of 5 to 10 seconds. A key through the wrapper: 0.089 ms in the middle of 300, against 0.025 without.

## Not tried

A real hand, a resize with the wrapper (this terminal has no accessibility permission, so no window could be resized), full screen, a second display, two windows on one ph, iTerm2, and an agent that really asks.

## Is another round needed?

Not for the question of the owner. The next step is his decision, so there is no ADR yet: whether ph gets a floating figure is a decision for ph and belongs in its record. If he says yes, the first thing to try there is the shader that leaves out the exact shape.

## To run the trials again

```sh
# from the root of a clone
python3 spikes/over/try.py tmp/shots
python3 spikes/over/shader_try.py tmp/shots
python3 spikes/over/latency.py
python3 spikes/window/try.py tmp/shots
python3 spikes/window/follow.py
python3 spikes/pane/try.py tmp/shots
python3 spikes/agents_try.py tmp/shots/agents.png
python3 spikes/cost.py
```
