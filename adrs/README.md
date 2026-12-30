# Architecture

These files say what phamiliar is today, one file for each area. They are the single source of truth: a change that alters a decision edits its file in the same change, and git history is the log. Where a file and the code disagree, the code wins and the file is fixed in the same change. The design record of the research in `.github/adrs/001-mascot/` stays as it was written.

| File | Covers |
|---|---|
| [plugin.md](plugin.md) | The plugin of ph in `plugins/phamiliar/`: its feed, its command, its list of who waits, the macOS window with the ghost, and its test |
| [spikes.md](spikes.md) | The five routes of the research in `spikes/`, the stage they run on, and how pictures and films are made |

## What it is

phamiliar is a plugin of [ph](https://github.com/axsaucedo/phactory), a terminal multiplexer for coding agents. A small ghost floats over the Ghostty window that shows ph and says in a speech bubble which agent waits for you. It needs macOS and Ghostty.

## What runs

| Process | Started by | Does |
|---|---|---|
| `plugins/phamiliar/feed` | ph, for as long as ph runs | reads from ph who waits, writes the line for the bubble, starts and ends the window |
| `Mascot`, built from `plugins/phamiliar/Mascot.swift` | the feed, one for a window of ph | the see-through macOS window with the ghost and its bubble |
| `plugins/phamiliar/waits` | ph, in a popup, on `C-a G` | lists who waits, and Enter goes to that pane |
| `plugins/phamiliar/phamiliar` | you, as `ph phamiliar WORDS` | writes the words for the bubble, or hides and shows the ghost |

There is no server and no port. The state is four small files in `plugins-data/phamiliar/` in the folder of ph (`~/.ph`): `say.txt`, `waits.txt`, `place.txt` and `hidden`, and beside them the built `Mascot`.

## How to run it

`make` lists the targets.

| Command | Does |
|---|---|
| `make setup` | checks that ph, swiftc, python3 and jq are there, and installs nothing |
| `make run` | links the plugin into your ph and starts it |
| `make window` | the ghost without ph, over the front window of Ghostty |
| `make test` | the plugin's own test, in a ph of its own that nobody sees |
| `make test-all` | every test that needs no screen, to the end, and how many passed. Before a merge |
| `make lint` | looks for mistakes in Python, shell, Swift and JavaScript. It needs ruff, shellcheck and node, which the plugin doesn't |
| `make try` | the plugin in a real Ghostty window behind the others, which needs a screen |
| `make film` | draws `docs/film.svg` again |
| `make clean` | removes what make wrote into `tmp/`, and leaves all else there |

## Where things are

| Folder | Holds |
|---|---|
| `plugins/phamiliar/` | the plugin, and the 24 frames of the ghost in `plugins/phamiliar/ghost/` |
| `plugins/try.py` | the plugin tried in a real window |
| `spikes/` | the five routes of the research, and the stage and tools they share |
| `tests/` | the check of `make clean` |
| `docs/` | the findings, the two proposals for ph, pictures, and the film with its script |
| `.github/adrs/001-mascot/` | the design record of the research |
