# Round 2: the gaps that needed no hand of the owner

All of it ran on 2026-12-26 after round 1, in Ghostty windows of our own behind the owner's, with a ph of our own.

## What held

- **The wrapper through every change.** `spikes/over/changes.py` makes a change, takes a picture of the window and looks for exactly one whole ghost where it should be. It held with a grid of 90 by 27, 189 by 57 and back to 130 by 40 cells, another tab and back, a zoomed pane, tmux in a pane, tmux split and printing, and a pane that prints without end. The last full run had 0 wrong. The check was itself checked: it sees a second ghost that is painted into a picture.
- **Back at the old size it is back at its old place,** to one pixel. It keeps its place as a share of the window.
- **An agent that ph itself has as blocked** makes the ghost speak. `spikes/tools/agent.py` reports its state with OSC 7501 from a pane. The words were there 0.03 and 0.08 seconds later in two runs.
- **The shader can leave the ghost alone by its colours.** With a box and a test for the ghost's colours the lines round it stay ph's own. A piece of a bright line, two pixels wide, was left.

## What broke

- **The bubble stayed after the answer.** Emptying the file is another kind of news on macOS, and the wrapper and the window did not listen for it. Round 1 called this good, since it looked at the file and not at the screen. Both listen now. For the wrapper a trial checks the bubble that is shown, and for the window its size was seen to shrink.
- **A zoomed pane cuts the ghost at its edge,** if the ghost stands over that edge. It is the same fault of the shader as between two panes. The trial for the zoom therefore puts the ghost inside the pane.

## How the grid was changed

By the size of the letters in the settings of our own Ghostty, and a signal to read them again. No window was dragged by its corner, since that needs a permission.

## Still not tried

A real hand, a window dragged by its corner, full screen, a second display, two windows on one ph, iTerm2, a real Claude or Codex.

## To run it again

```sh
# from the root of a clone
python3 spikes/over/changes.py tmp/shots
```
