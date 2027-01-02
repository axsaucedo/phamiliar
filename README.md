<h1 align="center"><img src="docs/banner.png" alt="phamiliar: the ghost that speaks" width="820"></h1>

A small ghost that flies over the panes of [ph](https://github.com/axsaucedo/phactory), a terminal multiplexer for coding agents. It pulls faces, you can drag it and drop it, and rarely it tells a joke. It is only a mascot: it brings you no news and asks for nothing.

![A window of ph with two panes of text. The ghost floats over the right one with closed, smiling eyes, and the bubble beside it says: I would tell you a UDP joke, but you might not get it. The text shows through the bubble.](docs/pictures/joke.png)

**It is young.** Nobody has lived with it yet. Every drag in its trials was made by a program.

## What you need

- **A ph whose feeds have `float`.** ph itself draws the ghost, and a plugin asks for that with this request from its feed, the program that runs beside ph for it. The public phactory has it since 30 December 2026. `make test` fails with an older ph.
- macOS. The bubble is drawn with what macOS brings. It was built and tested on macOS 27 on Apple silicon only.
- A terminal that shows pictures in the kitty graphics protocol. It was tested in [Ghostty](https://ghostty.org) only.
- Apple's command line tools (`xcode-select --install`), for `/usr/bin/python3` and `make`. The plugin uses nothing outside Python's standard library.
- `jq`, only for `make test`.

## Try it

```sh
git clone https://github.com/axsaucedo/phamiliar.git
cd phamiliar
make setup    # looks whether ph, python3 and jq are there, and installs nothing
make test     # the plugin's own test, in a ph of its own that nobody sees
make run      # links the plugin into ~/.ph/plugins and starts it in your ph
```

Type `make run` in a pane of the ph that you use. The ghost begins at the top right.

| What happens | What the ghost does |
|---|---|
| nothing | it blinks, and every 20 to 45 seconds it flies to another place near the one where you dropped it |
| you drag it | it follows your hand. When you let go it slides wholly into one pane, is dizzy for a moment, and stays there for a minute. It knows the place after a restart too |
| you click it | it looks surprised for a second |
| an agent finishes or breaks off, or a pane opens | now and then it hops, or pulls a face, at most once in 2 minutes |
| rarely | it tells a joke for 8 seconds: the first after 2 to 5 minutes, and then one every 25 to 60 minutes |

The jokes are the lines of [plugins/phamiliar/jokes.txt](plugins/phamiliar/jokes.txt). Change them as you like, and `ph plugins restart phamiliar` takes them.

If no ghost comes, type `ph plugins`: under `phamiliar` it says `feed: running` when the plugin runs.

To take it out again, remove the link `~/.ph/plugins/phamiliar` and type `ph restart`. Your tabs come back and agents are resumed, but other programs in panes end.

## What works

- The ghost floats over all panes, and the text under it stays
- A click beside it goes to the pane under it. ph gives it the mouse by whole cells, so a clear corner within one of its cells counts as the ghost
- It rests only inside of one pane, never on the line between two
- Its place is kept as a share of the panes' room, so its trips still go round it after a resize
- It never has a key, and it goes when ph goes
- ph hides it while a popup or a list is open, while you select, where the cursor is, and over a pane that asks you something

## What is missing on purpose

- **It says nothing about your agents.** It doesn't say who waits, and a click leads nowhere. ph has its own list for that
- **There is one float in all of ph.** If another plugin has it, the ghost doesn't show
- **It tells no joke where there is no room** for the bubble beside it in its pane
- Linux, more than one ghost, and tips that nobody asked for

## Five ways to make a ghost hover

Before ph could float a picture there were five trials: a picture inside a pane, a scene of a 2D engine, a popup of ph, a wrapper round ph, and a macOS window. [docs/findings.md](docs/findings.md) shows each in pictures and says what breaks. The trials are still in `spikes/`, and they need more than the plugin does: `swiftc`, Pillow, tmux on your `PATH` for the two that put tmux in a pane, and `e2d` for the scene of the 2D engine.

## How it is checked

| Check | What it does | State |
|---|---|---|
| `make test` | four small tests without a window. `make clean` leaves what is not its own, a picture that ph refuses is written down as an error, a click in mid-flight leaves the ghost inside of one pane, and the ghost runs for 12 seconds in a ph of its own that refuses nothing of it. The first 3 each print a line with `ok`, and the last prints `true` and `phamiliar: its test passed` | passed on 1 January 2027 |
| `make try` | the ghost in a real Ghostty window behind the others: it flies, is dragged, dropped and tells jokes. It checks that the place is kept, that ph refused nothing and that all is closed at the end, and takes pictures for you to look at. It needs `swiftc` | passed on 28 December 2026 by the project's record, and was not run again since. It needs a screen |

Not checked by anything: a real hand, a real agent such as Claude Code or Codex that finishes, a day of use, what it costs in processor time and battery, another terminal than Ghostty, full screen, a second display, and two windows on one ph. That the ghost hides over a pane that asks is ph's part, and no test here looks at it. `adrs/` says how the parts work and why.

## License

[Apache-2.0](LICENSE). [NOTICE](NOTICE) says what comes from where.
