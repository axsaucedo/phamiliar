# The ghost floats in ph: the smallest change

A proposal for ph, of 27 December 2026. The session that builds ph agreed to it on that day, with three conditions that are worked in below. Nothing of it is built: it comes after the next restart of ph, and that session first counts the lines for the owner. Its guess is 150 to 200. The owner said yes to four things: the ghost floats in ph itself, it speaks only when somebody waits, a click goes to that pane, and there is one ghost for all of ph.

**The idea: ph keeps the ghost inside of one pane, and then the shader need not change.** ph's shader cuts a picture only between panes and behind a popup. Within a pane it was whole in every trial. So the ghost may be dragged anywhere, and when he lets go it slides to the nearest place that is wholly inside of a pane. The same happens when the layout changes. The option that lost is to tell the shader where the ghost is: all its numbers are in use.

**One new line for a feed.** ph has one float in all. The first plugin that asks has it.

```
{"op":"float","picture":"/whole/path/00.png","rows":5,"text":"release needs you: may I push?"}
{"op":"float"}
```

The second takes it away, and so does the end of the feed. When he clicks it, that feed gets `{"event":"pressed"}`.

**Four pieces in ph:**

1. **The picture.** Sent once to each window that shows pictures, and placed over the text (`z=11`, `C=1`) in the same update as the frame. Again after the screen was cleared, and in a new size when the size of a cell changes, which now follows the terminal in use. In `src/core/render.rs`, beside the pictures of panes.
2. **The bubble.** ph draws `text` in cells, as it draws a note, in the same pane as the ghost. It stands only over the top rows of that pane, so that it never covers the row with an agent's question or its input. In a pane that is too small there is no bubble. The ghost begins at the top right, so that the two stand together.
3. **The mouse.** In `fn mouse` of `src/core/keys.rs`, after ph's own drags and before all else: a press on the ghost is a new kind of drag. If it did not move, it was a click. The box of the ghost is enough, and cells are enough.
4. **The click counts as his.** After a click `may_move` lets the feed take him to a pane, once. The plugin then runs `ph focus` for the pane that waits. The click allows this one thing only: no popup, no key, no answer in his name.

**Left out on purpose:** motion, several floats, drags by the pixel, a place over the gaps. Each can come later without a change to the line above. While a popup is open the ghost is blurred with all the rest.

**What it saves:** the macOS window with about 200 lines of Swift, the search for that window ten times a second, and 1% of a processor core at rest. Then it works in each terminal that ph gives pictures to.

**How to see that it works:** a workflow drags it over a gap and finds it inside of a pane, clicks it and is in the pane that waits, and clicks beside it and is in the pane under it. A picture of a real Ghostty window shows one whole ghost after a resize, another tab and a zoom.

**Not tried:** the bubble in cells, and how the slide feels. A pane smaller than the ghost has no room for it: ph then takes the largest pane, and hides it if none is large enough.

What the wrapper showed about pictures over text, with the bytes, the costs and the traps, is in [the longer proposal](PROPOSAL-FOR-PH.md).
