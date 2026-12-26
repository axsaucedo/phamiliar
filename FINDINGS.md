# A ghost that hovers in ph: what works

Research of 26 December 2026. Yes, it is plausible. Two of the five routes do all that you asked for today, without a change to ph: the ghost floats over the panes, the text under it stays, you can drag and drop it, and any program can fill its bubble.

![The ghost says which agent waits](docs/pictures/speaks.png)

This is a real Ghostty window with a ph of its own. An agent was made to ask something, and the ghost said it by itself. The ghost is the one you chose, A, the glider.

## The answer in short

**It is a plugin of ph now.** You said on 26 December that it could be a project of its own and a good use of plugins. It is written and works in a ph of my own: ph starts it, it says who waits, `ph mascot "words"` makes it speak, and `C-a G` lists who waits, where Enter takes you there. It is not in your ph yet. [How to put it there](#the-ghost-as-a-plugin).

**ph should get four pieces for it.** Today the plugin brings a macOS window. If ph could float a picture itself, that window would not be needed, and a click could lead to the pane that waits. [What plugins lack](WHAT-PLUGINS-LACK.md) is the page for the session that builds them.

**Why ph is the right place.** ph knows which agent waits, where the panes are and where the mouse is, so it can do this best. The hard parts are proven in the spikes.

**To try it without a plugin, use the macOS window.** It works over your real ph as it is, and needs no permission from macOS. One command starts it and Ctrl C ends it:

```sh
spikes/window/run
```

Then, from any pane:

```sh
spikes/say "I can hear you"
```

**Two things I could not try.** I ran the window over a Ghostty of my own and not over yours, since that would have put it on your screen. And your hand: I may not move your pointer, so all drags and clicks here were made by a program, in the same form as real ones. A minute of your own dragging is the test that is missing.

## The ghost as a plugin

![It speaks, an agent asks, and C-a G shows who waits](docs/pictures/plugin-row.png)

These two commands put it into your staging copy, `ph --dev`, where your plugins are until you have reviewed them. I did not run them, since that copy is yours. It is a link, so nothing is copied:

```sh
ln -s plugins/mascot ~/.ph-dev/plugins/mascot
ph-dev plugins restart mascot
```

The first start builds the window, which takes some seconds. End `spikes/window/run` first, or you have two ghosts. To take it out again, delete the link and restart the staging copy with `ph-dev restart`.

**A click on it still only hides the bubble.** ph lets a plugin take you to another pane only after you typed in the plugin's own pane. That rule is good, so I did not go round it.

**It follows the front window of Ghostty.** If you have ph in one window and something else in another, it stands over the one in front.

## The idea, and the big choices

Think of a sheet of glass over the terminal. ph makes one page of text out of all its panes. A program in a pane can only write on its own part of that page. What hovers has to be on the glass, and the only question is who holds the glass.

![Where each route puts the ghost](docs/pictures/routes.png)

```mermaid
flowchart TD
    say["Any program or agent<br/>say 'p7 needs you'"]
    pane["A program in a pane<br/>routes 1 and 2"]
    ph["ph puts all panes<br/>into one screen of text"]
    popup["A popup of ph<br/>route 3"]
    wrap["The wrapper adds the ghost<br/>route 4"]
    ghostty["Ghostty draws it,<br/>then ph's shader changes it"]
    window["A window of macOS over it<br/>route 5"]
    you["What you see"]
    say --> pane
    say --> wrap
    say --> window
    pane --> ph
    popup --> ph
    ph --> wrap
    wrap --> ghostty
    ghostty --> you
    window --> you
```

1. **The ghost is a picture over the text, and not made of characters.** Characters lost, since each takes the place of a letter. Ghostty can lay a picture over text at any pixel, and gives the text back when it moves on.
2. **ph should hold the glass in the end.** A helper outside of ph lost as the final answer. It has to guess where ph draws, and ph's own lights are painted over what it adds.
3. **One plain command fills the bubble.** `say "words"` writes one small file that every spike watches. A server for messages lost: any agent can run a command, and there is nothing to keep running.
4. **It speaks when somebody waits for you, and is quiet else.** Tips like those of Clippy lost. ph already knows who is blocked and what they ask, so no agent has to learn anything new.
5. **It rests.** It glides for six seconds after something happened, then stands still. Endless motion lost, since Ghostty has to paint the window again for each step.

## The five routes

| | Hovers, text stays | Drag and drop | Others fill the bubble | At rest | Verdict |
|---|---|---|---|---|---|
| 1. Picture inside a pane | no, cuts a box out of the text | only in its pane, letter by letter | yes | not measured | no |
| 2. e2d in a pane | no, it fills its pane | only in its pane, smooth | yes | 0.2% of a core | no, but good for a home of its own |
| 3. Popup of ph | no, all else is blurred | no | yes | as e2d | no |
| **4. Wrapper round ph** | **yes** | **yes, to the pixel** | **yes** | **0.4%** | **works, cut at the lines between panes** |
| **5. macOS window** | **yes** | **yes, to the pixel** | **yes** | **about 1%** | **works best today** |

The two that work, in pictures: [the window](#5-a-macos-window-that-follows-ghostty) and [the wrapper](#4-a-wrapper-round-ph). You need not run anything to judge them.

One percent of a core is nothing you would notice. While the ghost moves, the wrapper makes Ghostty work about 3% more, and at rest nothing more.

Each command below, but the one above, opens a new Ghostty window in front, with a ph of its own and made-up panes. Your ph is not touched. Close the window to end it.

### 5. A macOS window that follows Ghostty

![The macOS window](docs/pictures/window.gif)

The same as four pictures, from left to right and down: it rests, it speaks, it is dragged, and an agent needs you.

![The macOS window in four steps](docs/pictures/window-row.png)

A small see-through window stands just over Ghostty. It moves and shrinks with it, and goes away with it. It never took the focus in the test. A click beside the ghost goes to Ghostty.

**What breaks:** it knows the window and not ph. It stays when you change the tab, and it cannot stay with one pane. It looks for Ghostty ten times a second, so it comes a moment late when you move the window. Zoom and tmux do not matter to it. With several Ghostty windows it goes to the one in front.

```sh
spikes/see window
```

### 4. A wrapper round ph

![The wrapper](docs/pictures/over.gif)

The same as four pictures. In the last one ph's shader cuts the bubble between two panes:

![The wrapper in four steps](docs/pictures/over-row.png)

You start `over.py ph` in place of `ph`. It passes everything on, and lays the ghost on top between two pictures of ph. It keeps the clicks on the ghost and passes on all others. A key takes 0.06 thousandths of a second longer, which nobody can feel.

**An agent asks, and is answered.** A program in a pane told ph that it is blocked, in the way ph reads it from agents. The ghost said its question in less than a tenth of a second. After the answer the bubble went.

![Quiet, an agent asks, answered](docs/pictures/agent-row.png)

**It holds when all changes under it.** Larger letters, smaller letters, another tab, a zoomed pane, tmux in a pane, and a pane that prints without end. After each step a program looked at a picture of the window and found one whole ghost at its place.

![Larger letters, smaller letters, another tab, a zoom, tmux, a flood](docs/pictures/changes-row.png)

**What breaks:** ph's shader, which draws the lines and lights, paints over the ghost between two panes. Behind a popup it blurs the part of the ghost that is not over the popup ([picture](docs/pictures/over-a-popup.png)). The wrapper cannot help that, and ph can.
```sh
spikes/see over
```

### 1 to 3. What stays inside a pane

![A picture inside a pane cuts a box out of the text](docs/pictures/inside.png)

**1, a picture inside a pane.** ph refuses a floating picture and says so. The kind that it allows stands in place of letters, so there is an empty box round the ghost.

![e2d](docs/pictures/e2d.gif)

**2, e2d.** The nicest to write, 40 lines, with smooth motion. But a scene is one full picture, so nothing shows through. When you drag the ghost out of the pane, ph does not tell e2d that you let go. It then sticks at the edge and costs 44% of a core until you click again.

![A popup of ph](docs/pictures/popup.png)

**3, the popup.** It takes all your keys, blurs the rest, cannot be moved, and there is only one at a time. That is right for a question and wrong for a companion.

```sh
spikes/see pane
spikes/see e2d
spikes/see popup
```

## What exists already

**We found nobody who does all of it.** These come closest. They were read about and not run. [The full list](.github/adrs/001-mascot/research/what-exists.md) has about thirty, with links.

| Project | What it does | What it teaches |
|---|---|---|
| [terminal-pet](https://github.com/Zezoo123/terminal-pet) | a macOS window that follows the terminal, with `pet say` for the bubble. It even has a ghost | the same as our route 5, so that way is proven |
| [herdr-mascot](https://github.com/timmo001/herdr-mascot) | a picture over the active pane of another multiplexer in Rust. Linux only, and given up | drawn from outside, it covers menus and is wiped away. The multiplexer should draw it |
| [agent-adjutant](https://github.com/syarihu/agent-adjutant/pull/1067) | a draggable figure with a bubble over a terminal in a web page | replaced after eight hours, since the bubble cut long messages short |
| [cmux](https://github.com/manaflow-ai/cmux/pull/21738) | a draggable pet with notices of agents, over all apps | keeps its place, and tells a click from a drag |
| Claude Code's [/buddy](https://ponymux.com/guides/claude-code-codex-session-pets) | a small creature beside the prompt, taken out again after days | people asked for it back |

The lesson for the bubble: one short line, and a click that leads to the rest.

## What ph would need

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

This is a proposal, and nothing in ph was changed. Here it is in short. [The whole proposal](PROPOSAL-FOR-PH.md) is a page of its own for the session that builds ph.

1. **A figure that floats.** ph sends the picture to each window itself, above the text, and again after it has cleared the screen. It keeps the place as a share of the window, so that it fits after a resize. The wrapper shows that Ghostty does its part.
2. **The mouse first.** Before a click goes to a pane, ph looks whether it is on the ghost. If so the ghost has the mouse until you let go, as ph does already when you move the line between two panes.
3. **The shader must know where the ghost is.** I tried this on a copy of your shader. Left is today. In the middle the shader leaves a box round the ghost alone: the ghost is whole, but ph's plain grey lines show. At the right it leaves alone only what has the ghost's colours in that box: that is nearly clean, with a small piece of a bright line left beside the ghost.

![Today, with a box, and with the ghost's colours](docs/pictures/shader.png)

4. **Words.** `ph say "words"` for any program. Without it the ghost says what ph knows already: who waits, and for what. Plugins could use the same through `ph feed`.
5. **By itself useful:** a program that got the press of the mouse should also get the release, wherever you let go. This is what makes e2d's ghost stick, and it touches every program that you drag in.

A terminal without the shader or without pictures shows no ghost and loses nothing, since the status line says the same.

## What is thin

- **Not tried:** your real hand, a window dragged by its corner (the wrapper was tried with larger and smaller letters, which changes the grid in the same way), full screen, a second display, two windows on one ph, iTerm2.
- **The agent that made the ghost speak was a small program.** It reported to ph in the way that agents do, but no real Claude or Codex was behind it.
- **The spikes are trials and not products.** The wrapper is about 200 lines of Python and the window about 200 lines of Swift.

## Questions for you

1. **Shall ph get the pieces, so that the ghost can be a plugin without a window of its own?** This was "shall it be built into ph" until you said plugin.
   - Yes: ph lets a plugin float one picture with a bubble over all panes, and gives it the mouse. Other plugins can use that too. It is the first time that a plugin shows something outside of its own pane beside words.
   - No: the plugin stays as it is, with its macOS window. It works, but only over Ghostty, and a click cannot lead anywhere.
   - I say yes, after a few days with the plugin as it is. They show whether you want a companion at all.
2. **Shall it speak only when somebody waits for you?**
   - Yes: it is a second notice, at the place where you look. It is silent most of the day.
   - No: it also says what is done, or what an agent wants to tell. More alive, and sooner annoying.
   - I say yes, with `ph say` for the exceptions.
3. **Shall a click on it bring you to the pane that waits?**
   - Yes: it becomes a button and is of use. You then hide the bubble in another way, for example with a right click.
   - No: a click hides and shows the bubble, as in the spikes.
   - I say yes.
4. **One ghost for all of ph?**
   - Yes: one figure to look at, and it names the pane.
   - No: a small one on each pane whose agent waits. You see where at once, but many of them hide text.
   - I say one.

## Small choices, and how to undo them

| Choice | To change it |
|---|---|
| The ghost rests after 6 seconds | `MASCOT_REST=60` before the command of the wrapper |
| It begins at the bottom right and remembers where you dropped it (wrapper only) | delete `tmp/place.txt` |
| Its eyes are dark and not holes, so that no text shows through | `spikes/common/ghost.py` draws it |
| To let it speak for the agents of your real ph | run `spikes/agents.py` in a pane. It only listens. Not run against your ph |

## Where to read more

- [What the plugin interface lacks for it](WHAT-PLUGINS-LACK.md), and [the plugin](plugins/mascot)
- [The proposal for ph](PROPOSAL-FOR-PH.md)
- What was tried and measured: [round 1](.github/adrs/001-mascot/research/round-1-findings.md), [round 2](.github/adrs/001-mascot/research/round-2-findings.md)
- [What exists already](.github/adrs/001-mascot/research/what-exists.md)
- [The question as it was asked at the start](.github/adrs/001-mascot/research/proposed-research.md)
