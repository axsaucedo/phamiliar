# Proposed research: a mascot that hovers in ph

Approved under the owner's mandate, line 1, by the master session on 2026-12-26: it downloads nothing and spends nothing.

## The question

Can a small friendly ghost float over the panes of ph, say things in a bubble of its own, and be dragged and dropped anywhere? By which route, and what would ph need for the best version?

## What we know before we begin

- The figure is settled. On 2026-12-26 at 16:13 UTC the owner chose ghost A, the glider, in the branding notes of ph. Every spike uses it, so that he compares routes and not drawings.
- ph passes a picture on only when characters stand for it in the pane's cells. Such a picture replaces the text under it, and it cannot leave its pane.
- ph has one popup at a time. It takes the keys, and it dims what is behind it.
- Ghostty itself can lay a picture over text at any pixel, without touching the text. Only ph in between refuses that.

## Desk research

What puts a character in or over a terminal, an editor or a desktop: what it does, how, and what is worth taking. Sources are read and linked. What could not be read is listed as not read.

## The spikes

Each tests one guess with the least code that can, and leaves a real picture or film.

| | Guess | Would be wrong if |
|---|---|---|
| 1. Popup | ph as it is can hold a mascot in a popup | it blocks the work under it |
| 2. e2d | the engine gives motion, dragging and a bubble in a pane for a few lines | it cannot leave its pane, or eats text |
| 3. Wrapper | a small program around ph can lay the ghost over everything with the terminal's own pictures, and take the mouse only on the ghost | what it adds breaks what ph draws |
| 4. Window | a see-through macOS window can follow Ghostty and be dragged, with no permission asked and no focus taken | it needs a permission, or steals clicks |

Of each we ask the same: does it hover without eating text, can it be dragged, can a program make it speak, what does it cost at rest, and what breaks (zoom, resize, a tab change, tmux inside).

The result is a page for the owner, `FINDINGS.md`, with a proposal of what ph could offer.
