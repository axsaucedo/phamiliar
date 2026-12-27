# Working in phamiliar

A plugin of ph (phactory): a ghost that floats over the Ghostty window of ph and says which agent waits. macOS only.

## Architecture

- `adrs/` is the current architecture and the single source of truth. Read `adrs/README.md` first.
- A change that alters a decision updates its file in `adrs/` in the same change, and the commit or pull request names the file and decision.
- If `adrs/` disagrees with the code, the code wins: fix the file in the same change.
- `.github/adrs/001-mascot/` is the design record of the research. Leave it as written.

## Parts

- `plugins/phamiliar/` is the product: `plugin.conf`, `feed`, `phamiliar`, `waits`, `Mascot.swift`, `check` and the frames in `ghost/`.
- `spikes/` holds the trials of the research. `spikes/stage.py` and `spikes/tools/` are also used by `plugins/try.py` and `docs/film.py`.
- `docs/` holds the findings, the two proposals for ph, the pictures and the film.

## Commands

Run everything through `make`, which lists the targets.

- `make test` before a commit. It needs ph and jq, and no screen.
- `make try` after a change to `Mascot.swift` or `feed`. It opens a Ghostty window behind the others and needs a screen and ffmpeg.
- `make film` after a change to what a command of the plugin prints.

## Rules

- **Keep it simple.** The simplest thing that works. Fewer files and fewer lines win.
- **Never touch the ph of whoever runs the code.** A test or trial starts a ph of its own with `Stage` in `spikes/stage.py`, or with a `PH_DIR` of its own. Only `make run` writes into `~/.ph`.
- **Never move the real pointer and never take the focus.** A window of a trial opens behind the others and is closed by its process id. Hands are programs: `hand` and `drag` in `spikes/stage.py`, `test` in `Mascot.swift`.
- **A check of the data is not enough for what is seen.** After a change to the window, look at a picture of it.
- **Never weaken, skip or delete a check to make it pass.**
- **No path of one machine.** Paths come from the place of the file or from the environment. Temporary files go to `tmp/` in the clone.
- **No new dependencies.** The plugin needs Apple's command line tools only: `/usr/bin/python3` with its standard library, and `swiftc`.
- **Pictures and films show made-up panes only,** from a stage, never a window that somebody works in.
- **Commits.** Small, one logical change each, with a conventional subject and a body that says why and how it was verified.
- **Writing.** Short plain sentences, straight quotes, no emojis, no hard-wrapped Markdown, diagrams in Mermaid. Code comments say why, not what.

## Agent instruction files

`.github/copilot-instructions.md` is the one real file. `CLAUDE.md` and `AGENTS.md` at the root are symlinks to it. Only ever edit the real file.
