# The plugin

Scope: `plugins/phamiliar/`, `plugins/try.py`

The plugin makes a ghost float over the window of ph and say who waits. ph gives a plugin a feed, a command, a key with a popup, and a test, but no way to draw over its panes. So the plugin brings a small macOS window of its own, and everything else goes through what ph offers. It runs only on macOS with Ghostty.

## ph starts and ends everything

`plugins/phamiliar/plugin.conf` names the four programs. ph runs `feed` for as long as it runs, and the feed starts the window. When ph goes, the feed reads the end of its input and leaves at once (`hear` in `feed`), and the window is killed with it.

Why: nothing is left running when ph is closed, and there is nothing to start by hand.

## Who waits comes from ph's own list

The feed reads the `waiting` events of `ph feed` and keeps only the rows whose group is `holds`. The bubble says the first row as `WHO needs you: MESSAGE`, cut at 300 characters, and `(and N more)` for the others. The entry in ph's sidebar says `N waiting` or `quiet`.

Why: ph already knows who is blocked and what they ask. A second list would go wrong, and no agent has to learn anything new.

## Files carry the words

The feed writes the line of who waits to `waits.txt`. `ph phamiliar WORDS` writes to `say.txt`, without control characters and at most 300 characters. The window watches both files and shows the first that is not empty, with `waits.txt` first (`say` in `Mascot.swift`).

Why: any program or agent can run one command or write one file. There is no protocol to speak and no server to keep up.

## The ghost is a macOS window that follows Ghostty

`Mascot.swift` opens a borderless, see-through panel that never takes the focus and is in no Dock. Ten times a second it asks macOS for the bounds of the Ghostty window and places itself just over it (`follow` and `place`). The feed finds the Ghostty that shows this ph by looking who is at the other end of ph's socket (`client` in `feed`) and gives its process id as `--pid`.

Why: a program in a pane can only write on its own part of the screen, and ph's shader paints over pictures between panes. A window of the system is the one way to hover over all panes without a change to ph. Bounds of windows need no permission from macOS, and titles would.

## The place is kept as a share of the window

`at` in `Mascot.swift` is the middle of the ghost as two numbers from 0 to 1, saved to `place.txt` when it is dropped. The bubble stands at the left of the ghost when the ghost is in the right half, and else at its right.

Why: the place then fits after the window changes its size, and the bubble stays inside the window.

## Clicks beside the ghost go to the terminal

macOS gives a window every click inside its box, clear or not. So while the pointer is on no solid pixel of the ghost and not on the bubble, the panel ignores the mouse (`ours` and `follow`).

Why: the ghost stands over text that you work in. It may not eat a click that was meant for the pane under it.

## It moves for six seconds and then rests

After new words, a click or a drag the ghost glides for 6 seconds at 12 pictures a second, and then its timer ends (`wake`).

Why: every step makes macOS paint. At rest the window costs about 1% of a core, which is the timer that looks for Ghostty.

## A click hides the bubble, and C-a G leads to the pane

A click on the ghost without a drag hides or shows the bubble. To go to the pane that waits, `C-a G` opens `waits` in a popup, and Enter there runs `ph focus`.

Why: ph lets a plugin move you to another pane only after you typed in the plugin's own pane. That rule is good, so the plugin does not go round it.

## The window is built on the first start

The feed compiles `Mascot.swift` with `/usr/bin/swiftc` into `plugins-data/phamiliar/Mascot` when that is missing or older than the source, and the entry says `is built` meanwhile.

Why: no binary is kept in git, and Apple's command line tools are all that is needed.

## The test needs no window

`plugins/phamiliar/check` is what `ph plugins test phamiliar` runs, in a ph of its own that nobody sees: a stand-in reports itself blocked, the entry and `waits.txt` say so, `C-a G` and Enter go to its pane, and after the answer it is quiet. `plugins/try.py` does the same in a real Ghostty window and looks at the window of the ghost too. It needs a screen.

Why: the part that decides what the ghost says can be checked anywhere. Only the look needs a screen.
