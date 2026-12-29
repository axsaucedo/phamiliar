# The spikes

Scope: `spikes/`, `docs/pictures/`

The spikes are the five routes that the research tried for a figure that hovers in ph. They are trials and not products. They stay because `docs/findings.md` rests on them, `plugins/try.py` uses their stage, and each can be run to see what it does. What they found is in `docs/findings.md`.

## One folder for each route

| Folder | Route |
|---|---|
| `spikes/pane/` | a picture inside a pane, and a popup of ph |
| `spikes/e2d/` | a scene of e2d, a 2D engine that is not in this repository. Its program is named by `E2D` or found on the PATH |
| `spikes/over/` | a wrapper round ph that lays the ghost over its output |
| `spikes/window/` | the macOS window, `Mascot.swift`, which `spikes/window/run` builds and starts |

`spikes/see ROUTE` opens one route in a Ghostty window, for a person to try with the mouse. The window opens behind the others and closes after 10 minutes, or after `WINDOW_SECS`.

Why: each route can be read and run alone. The plugin uses none of them, since ph now draws the ghost itself.

## Every trial runs on a stage of its own

`Stage` in `spikes/stage.py` starts a ph daemon with a home folder, a socket and a folder of its own under `/private/tmp`, and can open a Ghostty window on it with a configuration of its own. The window always opens behind the others. It is closed by its process id, also when the script is killed or `WINDOW_SECS` are over (`spikes/tools/guard.py`). From your own ph only the lines of its Ghostty configuration that name the shader are read.

Why: a trial may not touch the ph that somebody works in, and it must be the same on every run.

## A hand is a program

The trials drag and click by writing the reports that a terminal sends for a mouse into the input of ph (`hand` and `drag` in `stage.py`, through `spikes/tools/relay.py`). The window is tried by events that it sends to itself (`test` in `Mascot.swift`). The real pointer is never moved.

Why: a trial that takes the pointer disturbs whoever sits at the machine. The price is that no trial shows how it feels to a hand.

## An agent is a stand-in

`spikes/tools/agent.py` reports its state to ph with OSC 7501, as the hooks of an agent do. A line typed into it is what it reports.

Why: a trial needs an agent that asks at a known moment and costs nothing.

## One file fills every bubble

`spikes/say WORDS` writes one file, which `MASCOT_SAY` names, and every spike watches it. `spikes/agents.py` listens to `ph feed` and writes who waits into it.

Why: the routes can be compared with the same words, and any program can fill the bubble.

## Pictures come from the real window

`shot`, `film` and `filmed` in `stage.py` take pictures of one window only, with `screencapture` and `spikes/tools/wincap.swift`, and ffmpeg makes the films. The trials show the 24 frames of an older ghost, which are kept in `spikes/frames/`. `spikes/common/ghost.py` draws the 16 pictures of the plugin.

Why: a picture that is drawn by hand can show what the program does not do.
