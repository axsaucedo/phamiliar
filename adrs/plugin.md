# The plugin

Scope: `plugins/phamiliar/`, `plugins/try.py`, `tests/`

The plugin is a ghost that flies over the panes of ph, can be dragged, and now and then pulls a face or tells a joke. It is only a feed of ph: it has no command, key, view or entry. It needs a ph whose feeds have `float`, a terminal that shows pictures, and macOS for the bubble.

## ph draws the ghost

The feed prints a line with a picture, its shape in cells and its place, and ph shows it above the text of all panes (`say` in `feed`). ph hides it by itself while a popup or a list is open, while you select, where the cursor is, in the tab of the phantom and over a pane that asks. ph ends the feed when it ends.

Why: ph knows where the panes, the cursor and the mouse are. A window of macOS over the terminal has to guess all that, and it needs a program of its own.

## It is a mascot and no messenger

It says nothing about who waits and names no agent. When an agent finishes or breaks off, or a pane is new, it reacts only half of the time, and at most once in 2 minutes (`react`). A click only surprises it.

Why: ph has a list of who waits. If the ghost reacted each time, it would be a signal that you have to watch.

## It rests only inside of one pane

`inside` finds the nearest place that is wholly in one pane with room for it. It is used after a drag and a click, for the end of each flight and when the panes change. In flight, and while it is held, it may cross the lines.

Why: ph draws over the lines between panes, so a ghost that rests on one would be cut.

## The place is kept as shares

Where you drop it is saved as two numbers from 0 to 1 in `plugins-data/phamiliar/place.json` in the folder of ph. Its trips go round that place, and after a drop it stays for a minute.

Why: shares still fit after the window changes its size. The plugin's own folder may not change, since ph turns off a plugin that was added when its files are others.

## A thread listens, and the main one moves

`hear` reads what ph says and puts it in a queue. When the ghost is taken or the panes change, it also sets `stir`, on which every flight, face and joke waits, so they end at once.

Why: a hand must not wait until a flight is over.

## The bubble is part of the picture

`say` draws the ghost with the bubble beside it as one PNG, with AppKit through `osascript`, at the side where the pane has more room. The cells of the bubble are `.` in the shape, so a click there goes to the pane. If the bubble doesn't fit into the pane, the ghost tells no joke. The jokes are the lines of `jokes.txt`.

Why: ph has one float, so the ghost and its bubble have to be one picture. AppKit is on every Mac, so nothing has to be installed or built.

## The pictures are drawn once and kept

`plugins/phamiliar/ghost/` has 16 PNGs, 8 for each side, and `shapes.json` with the cells that each covers. `spikes/common/ghost.py` draws them.

Why: the plugin then needs no program for drawing. The shape comes from the picture, so clicks beside the ghost reach the pane.

## What ph refuses is written down

ph answers a wrong line with `ok` false and the reason in `err`. The feed prints that to its error output, which ph keeps in `plugins-data/phamiliar/feed.log`.

Why: a refused picture is else only a ghost that doesn't show.

## Four tests need no window, and one trial does

- `plugins/phamiliar/check` is what `ph plugins test phamiliar` runs. The feed runs for 12 seconds in a ph that nobody sees, and ph has refused nothing of it.
- `tests/click` clicks while the ghost flies over the line between two panes, and looks where it rests.
- `tests/refused` gives the feed a picture that ph refuses, and looks for the reason in its errors.
- `tests/clean` tries `make clean` on a copy.
- `plugins/try.py` is `make try`: a real Ghostty window behind the others, with a drag, a drop, jokes and pictures of it all. It needs a screen.

Why: whether ph takes the lines can be checked anywhere. How the ghost looks can only be seen in a picture of a window.
