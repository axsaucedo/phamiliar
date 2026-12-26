# Proposal for ph: a ghost that floats over the panes

**New since 19:10 GMT on 26 December:** the owner wants the ghost as a plugin. So ph should get the pieces below for any plugin, and not a ghost of its own. The plugin is written, and [what the plugin interface lacks](WHAT-PLUGINS-LACK.md) says which words it needs. The parts on the layer, the mouse, the shader and the costs hold as they are.

For the session that builds ph. You need nothing else from this repository to begin. **The owner has not said yes yet.** Four questions wait for him ([part 9](#9-what-the-owner-still-decides)). This page says what to build if he does, and which parts his answers change.

Places in ph's code are as of commit `a3472aac` of 26 December 2026. Look them up again, since ph moves fast.

![The ghost says which agent waits](docs/pictures/speaks.png)

## 1. What he gets

One small ghost floats over all of ph. When something waits for him it says who and what, in one short bubble. He drags it where it does not disturb him, and it stays there. When he has answered, the bubble goes.

The mascot is his candidate A, the glider, in `branding/` of ph.

## 2. How it behaves

This is what the wrapper in this repository does, tried in a real window with ph's own shader. Where the proposal goes further it says so.

| When | Then |
|---|---|
| Nothing waits | The ghost stands still, with no bubble |
| Something begins to wait | It moves for 6 seconds and the bubble says it: `release needs you: may I push the tag v1.2?` |
| Several wait | The one that came last, and `(and 2 more)` |
| It is answered | The bubble goes at once |
| He presses on the ghost and moves more than 3 pixels | It follows the hand, to the pixel, anywhere in the window |
| He lets go | It stays there, also after a restart |
| He clicks it without moving | The bubble hides or shows. **The proposal: go to the pane that waits** (question 3) |
| He clicks beside it, also in a clear corner of its picture | The click goes to what is under it, as if there were no ghost |
| The window or the letters change size | It keeps its place as a share of the window, and is never outside |
| He changes the tab, zooms a pane, opens a popup | It stays where it is, on top |
| The ghost is in the right half | The bubble is at its left, else at its right |

It covers what is under it and changes none of it: the text is there again when it moves on. It takes no key and never the focus.

## 3. What ph must offer

There are four parts. The first two are enough for a first version, the third makes it beautiful in Ghostty, and the fourth is small.

![How it would go in ph](docs/pictures/in-ph.png)

```mermaid
sequenceDiagram
    participant A as An agent
    participant P as ph
    participant G as Ghostty
    participant Y as You
    A->>P: I am blocked, may I run make release?
    P->>G: the ghost and its bubble, over all panes
    G->>Y: you see it, and the text under it stays
    Y->>P: you drag the ghost
    P->>G: the ghost at its new place
    Y->>P: you click the ghost
    P->>Y: the pane that waits comes to the front
```

### A. A layer that floats

Today ph lets a picture through only if characters stand for it, and those take the place of text. For the ghost ph itself sends the other kind, a picture placed over the text. No program in a pane needs to be allowed that.

**Where:** `src/core/render.rs`, where the pictures of panes are added to a client's bytes (`cl.pictures(g, &self.panes)`). Only for clients with `pictures`. All others get no ghost.

**What is sent.** Once for each window and size of a cell, each frame of the ghost as a PNG in pieces of 4096 bytes:

```
ESC _G a=t,f=100,i=ID,q=2,m=1;BASE64 ESC \      ... m=0 on the last piece
```

Then, for each place or frame that changes, inside the synchronised update of the frame:

```
ESC 7   ESC [ ROW ; COL H
ESC _G a=p,i=ID,p=1,C=1,z=11,X=DX,Y=DY,q=2 ESC \
ESC _G a=d,d=i,i=OLD,p=1,q=2 ESC \               the frame before, after the new one
ESC 8
```

`ROW` and `COL` are the cell of its top left corner, `X` and `Y` the pixels within that cell. `C=1` leaves the cursor alone, and `z` above 0 is over the text. A move is about 80 bytes, and no picture is sent again.

**What it needs to keep:** for each window, which frames it has and what is shown. For all, one place as two shares of the window, saved with the layout, since each window has its own size.

**The bubble** can be made in two ways:

- **In cells, as ph draws its popup and its notes.** I recommend this one. ph draws the whole screen anyway, so what the bubble covers comes back by itself. It has the terminal's own letters, works without pictures, and needs no code for fonts. Its price is that it jumps by a letter while the ghost glides by a pixel. **Not tried here.**
- **As a picture, as the wrapper does.** It glides with the ghost and may have letters of its own. But the daemon would need code that draws text. `view/` has some, with Core Text.

### B. The mouse

**Where:** the beginning of `fn mouse` in `src/core/keys.rs`, right after the part for a drag that goes on, and before popups, sidebar, tabs and panes.

1. A left press on the ghost begins a new kind of `Drag`. ph's own drags already keep the mouse until the button is up, wherever it goes, so the rest is there.
2. "On the ghost" means on a pixel that is not clear. The wrapper asks the picture. A rough shape is enough: an ellipse and a box.
3. While a ghost is shown the terminal has to report pixels (`CSI ? 1016 h`). `render.rs` asks for that only while a program in front wants it (`fine`). A press in letters would do, but then the ghost jumps by letters.
4. The bubble lets clicks through in the wrapper. In ph a click on it should do the same as one on the ghost.

### C. The shader must leave it alone

Ghostty draws the picture first and runs ph's shader over it. The shader paints the space between panes itself, and blurs what is behind a popup or a zoomed pane. So it cuts the ghost there. No program outside of ph can prevent that.

I tried two ways on a copy of the two shader files, each with one test more at the start of `mainImage`. The box was fixed in the copy:

![Today, with a box, and with a box and the ghost's colours](docs/pictures/shader.png)

- **Left, today:** the ghost is cut.
- **Middle, leave a box alone:** the ghost is whole, but ph's plain grey lines show in the box.
- **Right, leave alone what is in the box and has the ghost's colours:** the ghost is whole and the lines round it are ph's own. A piece of the bright line, two pixels wide, was left beside it, and the edge is a little rough. **I recommend this one.** ph finds its neon in the same way. The code is in [spikes/over/shader_try.py](spikes/over/shader_try.py).

A third way is to draw the ghost in the shader, as the φ is drawn. Then no picture is sent and no edge is wrong. I did not try it, and every pixel of the window would pay for the test.

**The numbers are full.** The shader needs the ghost's box, which is two numbers, and all 240 are in use (`docs/protocol.md`, section 10). The cheapest place I see is the 16th tab: it has four numbers, and a tab past the last one is drawn in cells already. That is your choice, and the version of the table goes up.

If the bubble is made of cells, it needs the same care as the popup's box: a second box in the shader, or it is cut between panes too.

### D. What it says

ph knows already. `Core::waiting()` in `src/core/inbox.rs` is the one list of what waits, with who, the words and since when, and it is what the sidebar, the status line and `C-a N` use. The ghost should be one more reader of it and keep no list of its own.

- Say the rows that hold somebody up (`HOLDS`). Whether also what broke off and what is finished is question 2.
- Change when a row comes or leaves (`comes`, `leaves_list`).
- A click does what `C-a N` does for that row (`open_item`).
- `ph say "words"` for any program or agent, shown until something waits or it is emptied. One line, 300 characters at most, without control characters (`short` in `src/core/feed.rs`).

Here the same went over `ph feed` from outside: a program in a pane reported itself blocked with OSC 7501, and the ghost said its question 0.03 and 0.08 seconds later in two runs.

### Settings

`ph look mascot=on|off` is enough, with the size at 5 rows. It should follow ph's rules for rest and power: no motion with `colours=off` or while the window has no focus, and less on battery.

## 4. What it costs

Measured in Ghostty 1.4.0 with ph's shader, in a window of 130 by 40 letters. Each number is one measurement of 5 to 10 seconds.

| | Processor |
|---|---|
| Ghostty, all at rest, without a ghost | 0.0% of a core |
| Ghostty, all at rest, with the ghost standing still | 0.0% |
| Ghostty, while the ghost moves, 12 pictures a second | 2.9% |

The 12 frames of the ghost are 204 KB for a window, sent once. The loop here is 24 frames and the wrapper uses every second one. The wrapper itself is not in the table, since ph would not need it.

**So the rule is: move for a moment, then stop.** At rest there may be no timer at all.

## 5. Traps, all met here

1. **Each of the terminal's two screens has pictures of its own.** One frame was sent before ph went to the second screen, and the ghost blinked once in every turn. Send the pictures after the switch.
2. **Clearing the screen takes the pictures away,** and so may a reset. Place them again after `ESC [ 2 J`, `ESC c` and a change of size. Take the old placement away too, or two ghosts can stand there.
3. **Never between the pieces of a sequence.** In ph this is given, since it writes whole frames.
4. **When the size of a cell changes the frames must be sent anew,** in the new size.
5. **A check that looks at the data is not enough.** The bubble once stayed on the screen after an answer while the file behind it was empty and the check was green. Only the picture showed it.

## 6. How to see that it works

These are the workflows of [spikes/over/changes.py](spikes/over/changes.py) and [spikes/over/try.py](spikes/over/try.py). After each step they take a picture of the window and look for exactly one whole ghost at its place.

1. Drag it from one pane to another: it lands to the pixel, and the focus has not moved.
2. Click beside it, and on its clear corner: the pane under it gets the click.
3. Larger letters, smaller letters, back: it keeps its share of the window, and is back at its old place.
4. Another tab and back, a zoom, a popup, tmux in a pane, a pane that prints without end.
5. An agent asks: the ghost says it. It is answered: the bubble is gone **on the screen**.
6. All at rest: ph sends nothing.
7. New for ph: the ghost right over the place where three panes meet is whole.

![Larger letters, smaller letters, another tab, a zoom, tmux, a flood](docs/pictures/changes-row.png)

## 7. What was not tested

- **A real hand.** All drags and clicks came from a program, as the reports that a terminal sends.
- **A real Claude or Codex.** The agent that asked was a small program that reports its state in the way ph reads.
- **Two windows on one ph,** full screen, a second display, iTerm2, a light background, a wallpaper.
- **The window dragged by its corner.** The grid was changed by the size of the letters, which reaches ph in the same way.
- **The bubble in cells,** and the ghost drawn by the shader.
- **The shader's colours with other settings of Ghostty** (`docs/look.md` says that it can hand over two forms of a colour), and what the added test costs.

## 8. A fault to mend in any case

**A program that you drag in does not hear that you let go, if you do so over another pane.** ph sends the movement and the release to whatever is under the pointer. In our trial with e2d the ghost stuck at the edge of its pane, and Ghostty went on with 44% of a core. The pane that got the press should get all until the button is up, as ph does for its own drags. e2d's `PH-FEEDBACK.md` has it since 25 December. It helps every program with a mouse, with or without a ghost.

## 9. What the owner still decides

| Question | What I recommend | If he says otherwise |
|---|---|---|
| 1. Give ph the pieces, so that the ghost is a plugin without a window of its own? | yes, after some days with the plugin as it is | the plugin stays as it is, with its macOS window, and part 8 stays |
| 2. Speak only when somebody waits? | yes, and `ph say` for the exceptions | also the rows of what broke off and what is finished |
| 3. A click leads to the pane that waits? | yes | a click hides and shows the bubble |
| 4. One ghost for all of ph? | yes | one for each waiting pane: a place for each, and no dragging across the window |

## 10. The order I would take

1. Part 8, alone.
2. The layer with the ghost, still, at a fixed place (A), with checks 3 and 4.
3. The mouse (B), with checks 1 and 2.
4. What it says, with the bubble in cells (D), with check 5.
5. The shader (C), with check 7.
6. Motion last, with check 6.

After step 4 it is of use. Without step 5 it is cut at the lines between panes.
