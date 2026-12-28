<h1 align="center"><img src="docs/banner.png" alt="phamiliar: the ghost that speaks" width="820"></h1>

A small ghost that floats over the panes of [ph](https://github.com/axsaucedo/phactory), a terminal multiplexer for coding agents, and says in a speech bubble which agent waits for you. You drag it where it does not disturb you, and any program can fill its bubble.

![A short film of the ghost over a window of ph with three made-up panes: it rests at the bottom right, says "Hi. I float over your panes.", is dragged to the middle of the window, and then says that p7 needs you.](docs/pictures/window.gif)

The same plugin from the command line, with what each command really prints:

![A film of the plugin's commands in a terminal: ph plugins shows the plugin as quiet, ph phamiliar fills the bubble, a stand-in for an agent asks whether it may push a tag, the plugin shows 1 waiting and the line of the bubble, C-a G lists who waits, Enter goes to that pane, and after the answer the plugin is quiet again.](docs/film.svg)

**It is young.** Nobody has lived with it yet. Every drag and click in its trials was made by a program, and every agent that asked was a stand-in.

## What you need

- macOS. It was built and tested on macOS 27 on Apple silicon only.
- [Ghostty](https://ghostty.org). It was tested with 1.4.0. The ghost looks for a window of Ghostty, so it shows in no other terminal.
- [phactory](https://github.com/axsaucedo/phactory) with `ph` on your `PATH`. Its page says how to install it. It was tested with ph 0.1.0.
- Apple's command line tools (`xcode-select --install`), for `swiftc`, `/usr/bin/python3` and `make`. The plugin uses nothing outside Python's standard library.
- `jq`, only for `make test`.

## Try it

```sh
git clone https://github.com/axsaucedo/phamiliar.git
cd phamiliar
make setup    # looks whether ph, swiftc, python3 and jq are there, and installs nothing
make test     # the plugin's own test, in a ph of its own that nobody sees
make run      # links the plugin into ~/.ph/plugins and starts it in your ph
```

Type `make run` in a pane of the ph that you use. The first start builds the window of the ghost, which takes some seconds. Then the ghost stands at the bottom right of the window and is quiet, until somebody waits for you or you give it words, from any pane of ph:

```sh
ph phamiliar "I can hear you"    # the ghost says it
ph phamiliar                     # and is quiet again
ph phamiliar --hide              # the ghost goes, and --show brings it back
```

| You do | What happens |
|---|---|
| nothing, and an agent asks you something | the ghost glides for six seconds and says `release needs you: may I push the tag v1.2?` |
| answer the agent | the bubble goes at once |
| drag the ghost | it follows your hand and stays where you drop it, also after a restart |
| click the ghost | the bubble hides, and shows again |
| click beside it, also in a clear corner of its picture | the click goes to the pane under it |
| `C-a G` | a list of who waits. Enter goes to that pane, `h` hides the ghost, `q` closes the list |

Who waits comes from `ph waiting`: those whose question or permission is open, and not those that have only finished. To see it without an agent, type `ph needs "look at the plan"` in one pane, and `ph needs --done` when you have seen it.

To take it out again, remove the link `~/.ph/plugins/phamiliar` and type `ph restart`. Your tabs come back and agents are resumed, but other programs in panes end. Until you do that, `ph phamiliar --hide` keeps the ghost away.

**Without ph,** `make window` puts the ghost over the front window of Ghostty, and `spikes/say "any words"` in another terminal fills its bubble. Ctrl C ends it.

## What works

- The ghost floats over all panes, and the text under it stays
- It says who waits from ph's own list, so no agent has to learn anything
- Several wait: it says the first and `(and 2 more)`
- It keeps its place as a share of the window, through a resize
- It never takes the focus or a key, and it goes when ph goes
- At rest it costs about 1% of a processor core, measured on 26 December 2026

## What is missing on purpose

- **A click does not lead to the pane that waits.** ph lets a plugin move you only after you typed in the plugin's own pane, so `C-a G` and Enter do that
- **It knows the window and not ph.** It stays when you change the tab, it cannot stay with one pane, and with two windows of Ghostty it stands over the one in front
- **It comes a moment late when you move the window,** since it looks for Ghostty ten times a second
- Linux, other terminals, more than one ghost, and tips that nobody asked for

The plan is that ph floats the ghost itself, and then the macOS window goes. [docs/floating-in-ph.md](docs/floating-in-ph.md) is the smallest change in ph for that, and [docs/proposal-for-ph.md](docs/proposal-for-ph.md) has the bytes, the costs and the traps. Neither is built.

## Five ways to make a ghost hover

Before the plugin there were five trials: a picture inside a pane, a scene of a 2D engine, a popup of ph, a wrapper round ph, and the macOS window. Two of them work. [docs/findings.md](docs/findings.md) shows each in pictures and says what breaks, and `spikes/see over` or `spikes/see window` opens one in a Ghostty window of its own for you to try. The trials in `spikes/` need more than the plugin does: Pillow, `rsvg-convert` to draw the frames again, tmux on your `PATH` for the two that put tmux in a pane, and `e2d` for the scene of the 2D engine.

## How it is checked

| Check | What it does | State |
|---|---|---|
| `make test` | `ph plugins test phamiliar`: in a ph of its own without a window, a stand-in asks, the plugin's entry and the line of the bubble say so, `C-a G` and Enter go to its pane, and after the answer it is quiet | passed on 28 December 2026, in five seconds |
| `make try` | the same in a real Ghostty window behind the others, with 17 checks that also look at the window of the ghost: it comes with the window, grows for a bubble, hides and shows, returns to its place, and goes when ph goes | passed on 27 December 2026 by the project's record. It needs a screen and ffmpeg. It answers its stand-in with `ph send`, which ph has refused since then, so its last steps would fail |
| `make film` | draws the second film above again from what the commands print | ran on 27 December 2026. It stands still at the answer with the ph of today, for the same reason |

Not checked by anything: a real hand, a real agent such as Claude Code or Codex behind the question, full screen, a second display, and two windows on one ph. `adrs/` says how the parts work and why.

## License

[Apache-2.0](LICENSE). [NOTICE](NOTICE) says what comes from where.
