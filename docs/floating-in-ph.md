# How the ghost floats in ph

ph draws the ghost itself, and a plugin asks for it with one line of its feed. The state is that of 29 December 2026, when the public [phactory](https://github.com/axsaucedo/phactory) did not have this yet.

```
{"op":"float","picture":"BASE64 OF A PNG","shape":["....#####.","...#######","..########",".########.","...##.##.."],"place":[80,3]}
{"op":"float"}
```

The first line shows the picture or moves it, and the second takes it away. The end of the feed does that too.

- **`picture`** is a PNG of at most 1 MB and 200000 pixels. Where it is clear, the text shows through. An empty one keeps the picture that ph has, so a step of a flight sends only the place.
- **`shape`** says which cells it covers, in at most 5 rows of 40. A `#` takes the mouse, in at most 50 cells, and a `.` leaves it to the pane under it.
- **`place`** is a column and a row, and may lie between two cells, so the ghost can glide.

ph tells the feed where the panes in front are, and when the ghost is held, moved and dropped. The feed says the new place itself.

```mermaid
sequenceDiagram
    participant Y as You
    participant P as ph
    participant F as The feed
    P->>F: among: where the panes are
    F->>P: float: picture, shape and place
    Y->>P: you press on the ghost
    P->>F: held, at this cell
    Y->>P: you drag it
    P->>F: moved, to this cell
    F->>P: float: the new place
    Y->>P: you let go
    P->>F: dropped, at this cell
    F->>P: float: a place inside of one pane
```

## What ph keeps for itself

- There is one float in all of ph, and the first plugin that asks has it.
- It never covers the tab row, the status line or the sidebar.
- ph hides it while a popup or a list is open, while a tab gets a name, while you select, where the cursor is, in the tab of the phantom and over a pane that asks.
- It never has a key.

## What a plugin still can't do

- Rest on the line between two panes: ph draws over it there. So the ghost slides into one pane.
- Give ph words for a bubble. The plugin draws its bubble into the picture, with letters that don't follow the font of the terminal.
- Take you to a pane by a click on the ghost. phamiliar doesn't need that, since it says nothing about who waits.

[The proposal of 27 December 2026](proposal-for-ph.md) asked for more than this, and [the findings](findings.md) show what was tried before.
