# Architecture

These files say what phamiliar is today, one file for each area. They are the single source of truth: a change that alters a decision edits its file in the same change, and git history is the log. Where a file and the code disagree, the code wins and the file is fixed in the same change. The design record of the research in `.github/adrs/001-mascot/` stays as it was written.

| File | Covers |
|---|---|
| [plugin.md](plugin.md) | The plugin of ph in `plugins/phamiliar/`: how it floats, flies, reacts and jokes, and its tests |
| [spikes.md](spikes.md) | The five routes of the research in `spikes/`, the stage they run on, and how pictures and films are made |

## What it is

phamiliar is a plugin of [ph](https://github.com/axsaucedo/phactory), a terminal multiplexer for coding agents. A small ghost flies over the panes, can be dragged, and rarely tells a joke. It is a mascot and says nothing about your agents. It needs macOS, a terminal that shows pictures, and a ph whose feeds have `float`.

## What runs

| Process | Started by | Does |
|---|---|---|
| `plugins/phamiliar/feed` | ph, for as long as ph runs | decides where the ghost is and what face it has, and tells ph, which draws it |
| `ph feed phamiliar` | the feed | the line to ph and back |
| `plugins/phamiliar/say` | the feed, for a moment at each joke | draws the ghost with its bubble |

There is no server and no port. The state is `plugins-data/phamiliar/place.json` in the folder of ph (`~/.ph`), and errors are in `feed.log` beside it.

## How to run it

`make` lists the targets.

| Command | Does |
|---|---|
| `make setup` | checks that ph, python3 and jq are there, and installs nothing |
| `make run` | links the plugin into your ph and starts it |
| `make test` | the tests, in a ph of their own that nobody sees |
| `make test-all` | every test that needs no screen, to the end, and how many passed. Before a merge |
| `make lint` | looks for mistakes in Python, shell, Swift and JavaScript. It needs ruff, shellcheck and node, which the plugin doesn't |
| `make try` | the plugin in a real Ghostty window behind the others, which needs a screen |
| `make clean` | removes what make wrote into `tmp/`, and leaves all else there |

## Where things are

| Folder | Holds |
|---|---|
| `plugins/phamiliar/` | the plugin, and the 16 pictures of the ghost in `plugins/phamiliar/ghost/` |
| `plugins/try.py` | the plugin tried in a real window |
| `spikes/` | the five routes of the research, and the stage and tools they share |
| `tests/` | the checks of `make clean`, of what ph refuses and of a click in mid-flight |
| `docs/` | the findings, how the ghost floats in ph, the proposal of before, and pictures |
| `.github/adrs/001-mascot/` | the design record of the research |
