# Working in phamiliar

A plugin of ph (phactory): a ghost that flies over the panes of ph, can be dragged, and rarely tells a joke. ph draws it. macOS only.

## Architecture

- `adrs/` is the current architecture and the single source of truth. Read `adrs/README.md` first.
- A change that alters a decision updates its file in `adrs/` in the same change, and the commit or pull request names the file and decision.
- If `adrs/` disagrees with the code, the code wins: fix the file in the same change.
- `.github/adrs/001-mascot/` is the design record of the research. Leave it as written.

## Parts

- `plugins/phamiliar/` is the product: `plugin.conf`, `feed`, `say`, `jokes.txt`, `check` and the pictures in `ghost/`.
- `spikes/` holds the trials of the research. `spikes/stage.py` and `spikes/tools/` are also used by `plugins/try.py`.
- `tests/` holds the checks that are not part of the plugin.
- `docs/` holds the findings, how the ghost floats in ph, the proposal of before, and the pictures.

## Commands

Run everything through `make`, which lists the targets.

- `make test` before a commit. It needs jq and a ph whose feeds have `float`, and no screen.
- `make try` after a change to `feed`, `say` or a picture. It opens a Ghostty window behind the others and needs a screen and `swiftc`.

## Rules

- **Keep it simple.** The simplest thing that works. Fewer files and fewer lines win.
- **Never touch the ph of whoever runs the code.** A test or trial starts a ph of its own with `Stage` in `spikes/stage.py`, or with a `PH_DIR` of its own. Only `make run` writes into `~/.ph`.
- **Never move the real pointer and never take the focus.** A window of a trial opens behind the others and is closed by its process id. Hands are programs: `hand` and `drag` in `spikes/stage.py`.
- **A check of the data is not enough for what is seen.** After a change to the ghost, look at a picture of it.
- **Never weaken, skip or delete a check to make it pass.**
- **No path of one machine.** Paths come from the place of the file or from the environment. Temporary files go to `tmp/` in the clone. Only a trial's stage has its folder under `/private/tmp`.
- **No new dependencies.** The plugin needs only `/usr/bin/python3` with its standard library, and `osascript`, which is part of macOS.
- **Pictures and films show made-up panes only,** from a stage, never a window that somebody works in.
- **Commits.** Small, one logical change each, with a conventional subject and a body that says why and how it was verified.
- **Writing.** Short plain sentences, straight quotes, no emojis, no hard-wrapped Markdown, diagrams in Mermaid. Code comments say why, not what.

## Agent instruction files

`.github/copilot-instructions.md` is the one real file. `CLAUDE.md` and `AGENTS.md` at the root are symlinks to it. Only ever edit the real file.
