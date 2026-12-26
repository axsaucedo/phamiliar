# What exists already (draft, being filled)

## The short answer

Nobody found so far does exactly this. The closest are herdr-mascot (kitty graphics over a multiplexer's panes, no bubble, no drag, Linux), cmux's Chief pet (a floating macOS panel with drag and notices), Herdr Pet and markhuot/agent-pets (desktop windows fed by Herdr), and terminal-pet (a macOS panel that follows the terminal window, with a bubble).

## Notes so far, all from pages read

- https://github.com/timmo001/herdr-mascot : TypeScript, Apache-2.0, archived, Linux only. Kitty graphics straight to each client's terminal. Stays above Herdr's popups. A full redraw wipes it for up to a second.
- https://github.com/manaflow-ai/cmux/pull/21738 : Chief pet, merged 2026-10-20, a floating panel, drag anywhere, notices, quick reply, off by default.
- https://github.com/Kherrisan/herdr-pet : Tauri window, drag, optional click-through and bubbles, Herdr socket.
- https://github.com/markhuot/agent-pets : Swift, MCP tool pet_notify puts text in a bubble, watches Herdr.
- https://github.com/Zezoo123/terminal-pet : Swift, MIT, follows the front terminal window, bubble, Unix socket.
- https://github.com/cbl-github/GhosttyPet : a ghost in its own window, drag and resize.
- https://github.com/n-parisi/pokepet and https://github.com/andywxy1/claude-pet : kitty graphics above text.
- Ghostty 1.4.0 release notes: 100% of the kitty graphics protocol, with relative placements and animation.
- Kitty spec: ESC[2J clears images, other text erasing must not, C=1 keeps the cursor, z below 0 is under text.
