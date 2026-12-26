# What exists already

Read on 2026-12-26. Stars and last push come from the GitHub API that day. Nothing was installed or run, so every behaviour below is what a README, a pull request or source code says. "Search only" marks what was seen in a search result and not opened.

## The short answer

No project was found that does all of it: a mascot over the panes of a terminal multiplexer that runs inside another terminal, with a bubble others can fill, and drag and drop. Each part exists, and four projects come close.

- [agent-adjutant](https://github.com/syarihu/agent-adjutant/pull/1067) had almost the whole idea, but in a web page. A draggable icon floated over its terminal, with a bubble for the agent's last message and a reply box. It merged on 2026-12-15 and [was replaced](https://github.com/syarihu/agent-adjutant/pull/1070) about eight hours later by a bar under the terminal.
- [cmux's Chief pet](https://github.com/manaflow-ai/cmux/pull/21738) is a draggable macOS panel with agent notices above it. cmux is itself a terminal app, and the pet floats over every app, not over a pane.
- [herdr-mascot](https://github.com/timmo001/herdr-mascot) draws with kitty graphics over the active pane of Herdr, a Rust multiplexer. Its README describes no bubble and no drag. It needs Linux, and it is archived.
- [terminal-pet](https://github.com/Zezoo123/terminal-pet) is a macOS panel that follows the front terminal window. Any script can fill its bubble. It knows windows, not panes.

## 1. Mascots of coding agents

"Over text" means that it covers text without replacing it.

| Project | How it is drawn | Over text | Drag | Bubble, and who fills it | Platform, licence, stars, last push | Take or avoid |
|---|---|---|---|---|---|---|
| Claude Code /buddy | Characters beside the prompt | No | Not seen | Yes, Claude Code itself | Added in 2.1.89, removed in 2.1.97, April 2026 ([guide](https://ponymux.com/guides/claude-code-codex-session-pets), [issue](https://github.com/anthropics/claude-code/issues/45596)) | People missed it |
| [Codex pets](https://learn.chatgpt.com/docs/pets) | Desktop: floating window. CLI: kitty graphics, sixel or iTerm2 | Desktop yes, CLI not stated | Can be moved | Status and chat tray, its own chats | macOS and Windows app, plus CLI. Not in tmux or Zellij | Four clear states |
| [clawd-on-desk](https://github.com/rullerzhou-afk/clawd-on-desk) | Electron window | Yes | Yes | Permission cards, from agent hooks | macOS, Windows, Linux. AGPL-3.0, 6975, 2026-12-26 | Card goes if you answer in the terminal |
| [OpenPets](https://github.com/OpenPetsHQ/openpets) | Desktop window | Yes | Not checked | MCP tool openpets_say, hooks, plugins | macOS, Windows, Linux. MIT, 1477, 2026-12-26 | Checks what a bubble may say |
| [alterhq/openpets](https://github.com/alterhq/openpets) | Native Swift window | Yes | Not checked | Local MCP server, CLI, Swift kit | macOS 14+. MIT, 111, 2026-05-14 | One pet for many tools |
| [agent-pets](https://github.com/markhuot/agent-pets) | Click-through window at the screen's bottom | Yes | Not stated | MCP tool pet_notify, CLI, hooks | macOS, Swift, no licence seen, 0, 2026-09-18 | Questions stay, info fades. Watches Herdr |
| [Herdr Pet](https://github.com/Kherrisan/herdr-pet) | Tauri window | Yes | Yes | Optional, from Herdr events | Rust. AGPL-3.0, 0, 2026-08-26 | Merges a burst of events |
| [cs pet](https://github.com/gabrielipcarvalho/claude-sessions) | Swift window | Yes | Yes, snaps to edges | List on hover, no free text seen | macOS. MIT, 0, 2026-12-10 | A click jumps to the session's Ghostty tab |
| [screen-agents](https://github.com/kaio-souza/screen-agents) | Desktop window | Yes | Yes, can be thrown | Claude Code hooks, approvals | macOS, Windows, Linux. Rust, MIT, 0, 2026-12-26 | One Rust binary |
| [clippy-ai](https://github.com/producer102/clippy-ai) | Electron window | Yes | Yes | Hooks over local HTTP | Windows only. CC BY-NC, 2, 2026-04-21 | Avoid its tips every 45 to 90 seconds |
| [coding-buddy](https://github.com/ramarivera/coding-buddy) | Characters in the status line | No | No | MCP tool, with a hook as fallback | macOS, Linux. MIT, 469, 2026-11-12 | The model writes the line |

Also read: [agentpet](https://github.com/ntd4996/agentpet) (MIT, 413) and [PeachyPet](https://github.com/Sebastian-Su/peachy-code) (MIT, 0), windows with bubbles. [Hermes pets](https://hermesagent.com/docs/user-guide/features/pets) draw in the terminal and pop out to a window. [diypets](https://github.com/smresponsibilities/diypets) (MIT, 14) is a Rust desktop pet with an MCP server.

## 2. In or over a terminal or multiplexer

| Project | How it is drawn | Over text | Drag | Bubble | Platform, licence, stars, last push | Take or avoid |
|---|---|---|---|---|---|---|
| [herdr-mascot](https://github.com/timmo001/herdr-mascot) | Kitty graphics to each client's terminal, placed from Herdr's layout | Yes | None described, set positions | None described | Linux, TypeScript. Apache-2.0, 1, 2026-12-19, archived | Covers popups too, and redraws wipe it for up to 1 s |
| [terminal-pet](https://github.com/Zezoo123/terminal-pet) | macOS NSPanel that follows the window | Yes | None described | `pet say`, Unix socket | macOS 13+, Swift. MIT, 18, 2026-09-17 | Has a ghost. Hides when the terminal is not in front |
| [GhosttyPet](https://github.com/cbl-github/GhosttyPet) | macOS NSPanel, drawn in code | Yes | Yes | None described | macOS, Windows. No licence, 0, 2026-06-19 | A ghost already. No licence, so do not copy |
| [pokepet](https://github.com/n-parisi/pokepet) | Kitty graphics, placeholders in tmux | Yes, but not in tmux | None described | None described | Rust. Apache-2.0, 0, 2026-08-25 | Best notes on Ghostty and tmux |
| [claude-pet](https://github.com/andywxy1/claude-pet) | Kitty graphics to /dev/tty, z=1000 | Yes | None described | None described | TypeScript. MIT, 0, 2026-03-26 | ESC[2J from the agent wipes it |
| [ghostty-pets](https://github.com/mtak/ghostty-pets) | One Ghostty shader | Yes | None described | None described | GPL-3.0+, 0, 2026-10-30. Not tested on macOS | No described way to send it text |
| [kitty-terminal-pets](https://github.com/Soontosh/kitty-terminal-pets) | A narrow kitty window beside the shell | No | None described | None described | Linux, macOS. MIT, 3, 2026-07-13 | Two readers of one tty steal keys |
| [EveryBuddy](https://github.com/Dylan-Nihilo/EveryBuddy) | tmux side pane | No | None described | An LLM, from shell events | Node. MIT, 1, 2026-04-07 | Takes room from work |
| [buddy](https://github.com/JinyangWang27/buddy) | Its own pane | No | None described | Session states | Rust. MIT, 2, 2026-12-26 | Enter goes to the waiting session |

Zellij: no pet was found. Its [CLI recipes](https://zellij.dev/documentation/cli-recipes.html) show a borderless pinned floating pane, moved by command. tmux 3.7 and 3.8 added floating panes that the mouse can move (search only). WezTerm: no pet plugin was found.

Classics: [krabby](https://github.com/yannjor/krabby) (GPL-3.0, 246) and [cowsay](https://github.com/cowsay-org/cowsay) (GPL-3.0, 262) print to the terminal and do not hover. ponysay (GPL-3.0, 1328) is the same, from memory.

## 3. Editors

| Project | How it is drawn | Over text | Drag, bubble | Licence, stars, last push | Take or avoid |
|---|---|---|---|---|---|
| [vscode-pets](https://github.com/tonybaloney/vscode-pets) | In its own view (from memory) | No (from memory) | Not checked | MIT, 4219, 2026-12-08 | Includes a Clippy |
| [duck.nvim](https://github.com/tamton-aquib/duck.nvim) | A 2 by 1 floating window, blend 100 | In whole cells | None described | MIT, 756, 2024-03-08 | Under 100 lines, moved by a timer |
| [pets.nvim](https://github.com/giusgad/pets.nvim) | Kitty graphics through hologram.nvim | Not checked | None seen | 111, 2024-07-25 | Does not work in tmux |
| [u3ih/pets.nvim](https://github.com/u3ih/pets.nvim) | One float above the status line, kitty graphics or ASCII | In a strip | None seen | 2, 2026-09-14 | One timer, stops when nothing moves |
| [drop.nvim](https://github.com/folke/drop.nvim) | Falling characters, a screensaver | Not checked | None described | Apache-2.0, 351, 2025-10-28 | Only runs when idle |
| [cellular-automaton.nvim](https://github.com/Eandrju/cellular-automaton.nvim) | Animates the buffer's own text | No | None described | MIT, 2108, 2025-01-31 | Not a mascot |

## 4. Desktop pets and notch companions

| Project | What it is | Drag | Bubble | Platform, licence, stars, last push |
|---|---|---|---|---|
| [Shijima-Qt](https://github.com/pixelomer/Shijima-Qt) | Shimeji runner. The author blames Qt workarounds for its end | Not checked | None seen | macOS, Linux, Windows. GPL-3.0, 205, archived |
| [Desktop Goose](https://samperson.itch.io/desktop-goose) | A goose that grabs the mouse and leaves notes | Not checked | Notes | macOS, Windows |
| [OnekoMac](https://github.com/hellov3an/OnekoMac) | Cat that follows the cursor (search only) | Not checked | None seen | macOS. MIT, 19 |
| [Clippy](https://github.com/felixrieseberg/clippy) | Chat for local models, Electron | Not checked | Chat | 1421, 2025-11-15 |
| [clippy.js](https://github.com/clippyjs/clippy.js) | Clippy in a web page | Not checked | speak(text) | 2879, 2022-12-01 |
| [BongoCat](https://github.com/ayangweb/BongoCat) | Cat that mirrors keys and mouse | Movable window | None seen | macOS, Windows. Apache-2.0, 25373 |
| [WindowPet](https://github.com/SeakMengs/WindowPet) | Tauri overlay, click-through | Yes | None seen | macOS, Windows, Linux. MIT, 680, 2025-04-11 |
| [Coucou](https://github.com/Louis-CFM/coucou) | Notch friend that approves agent requests | Not checked | Notch panel | macOS 15+. MIT, 7757, 2026-12-25 |
| [Notchi](https://github.com/sk-ruban/notchi) | Notch sprites, hooks to a Unix socket | Not checked | Notch panel | macOS 15+. GPL-3.0, 1055, 2026-12-26 |

## Worth taking

1. One command that any program can call, such as `pet say "tests passed"`, over a Unix socket (terminal-pet).
2. Levels for a message. A question or an error stays, info and success fade (agent-pets).
3. Few states: running, needs input, ready, blocked (Codex pets).
4. A small drag threshold, so that a press that does not move is a click. Save the spot and clamp it to the visible area (cmux).
5. A short bubble, with long text elsewhere. agent-adjutant's [bubble](https://github.com/syarihu/agent-adjutant/issues/1068) cut messages short, so a bar and a panel replaced it.
6. Let the multiplexer draw the picture itself. herdr-mascot draws from outside, so it covers menus and is wiped by redraws.
7. Send the picture again after a clear, because Ghostty frees its data (pokepet). Do no work when nothing moves (u3ih/pets.nvim).
8. Respect reduced motion (Codex pets), and keep the bubble out of screen shares with `sharingType = .none` (cmux).

## Technique

### Kitty graphics, from the [official spec](https://sw.kovidgoyal.net/kitty/graphics-protocol/)

- Text and pictures can overlap. Negative z draws under text, and below -1,073,741,824 also under coloured cell backgrounds. So z of 0 or more is over text.
- C=1 leaves the cursor where it was.
- X and Y move the picture by pixels inside the first cell, and must be smaller than the cell.
- A relative placement (P, Q, H, V) follows its parent. H and V count whole cells. It is deleted with its parent, so a bubble could hang on the ghost.
- Unicode placeholders (U+10EEEE) are normal text cells. They move with the text, but they replace the text in those cells.
- ESC[2J should clear all images. Other commands that erase text must not affect them.
- Pictures scroll with the text.
- The spec text read has no mouse events for pictures. The multiplexer would do its own hit test with mouse reports. That is a conclusion, not tested.

### What Ghostty supports

- [Ghostty 1.4.0](https://ghostty.org/docs/install/release-notes/1-4-0), of 2026-10-27, says it covers the whole published spec. Animation and relative placements are new in it.
- Unicode placeholders are older ([issue 2015](https://github.com/ghostty-org/ghostty/issues/2015), closed in July 2024). The newer query that detects them is [still open](https://github.com/ghostty-org/ghostty/issues/14843).
- Its [renderer](https://github.com/ghostty-org/ghostty/blob/main/src/renderer/image.zig) has three layers: below cell backgrounds, below text, and above text.
- In its [source](https://github.com/ghostty-org/ghostty/blob/main/src/terminal/Terminal.zig), a complete erase clears the pictures.
- A proposal to let a picture survive ESC[2J, made for claude-pet, [was not merged](https://github.com/ghostty-org/ghostty/pull/11848). Do not use its K=1 key.

### A macOS window

- cmux and terminal-pet both use an NSPanel with `.borderless` and `.nonactivatingPanel`, not opaque, clear background, no shadow, level `.floating`, `hidesOnDeactivate = false`, on all Spaces, and `canBecomeKey` false.
- Apple says a [nonactivating panel](https://developer.apple.com/documentation/appkit/nswindow/stylemask-swift.struct/nonactivatingpanel) does not activate its app, and [ignoresMouseEvents](https://developer.apple.com/documentation/appkit/nswindow/ignoresmouseevents) makes the window transparent to the mouse.
- Clicks through only the transparent pixels: sources disagree (search only). Some say a borderless window does it until ignoresMouseEvents is set at all. Another says AppKit never does it, and polls the pointer to switch the flag. A spike must settle this.
- Following Ghostty: [CGWindowListCopyWindowInfo](https://developer.apple.com/documentation/coregraphics/cgwindowlistcopywindowinfo(_:_:)) gives window bounds. terminal-pet's [source](https://github.com/Zezoo123/terminal-pet/blob/main/Sources/terminal-pet/TerminalTracker.swift) says these need neither Accessibility nor Screen Recording.
- Window titles need Screen Recording (search only). An [article on Catalina](https://www.ryanthomson.net/articles/screen-recording-permissions-catalina-mess/) says that without it the call shows no prompt and returns less.
- The Accessibility API can report moves as events, and needs the user to trust the app (from memory). Apple's page only confirmed a function that checks for a trusted client.
- Neither API knows the multiplexer's panes. It must send pane positions and cell size itself (a conclusion).

## Not read

- Apple's page for AXObserverCreate: no usable text came back.
- Two Apple forum threads and one GitHub issue on click-through and window names: fetched, but the wanted text was not found.
- tmux's own notes on floating panes, OnekoMac and ponysay: search results or metadata only.
- The source of most desktop pets. "Not checked", "none seen", "none described" and "not stated" mean that the part read did not answer it.
