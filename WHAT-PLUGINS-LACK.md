# What the plugin interface lacks for the mascot

For the session that builds plugins in ph. On 26 December 2026 the owner said: "sounds like this pet approach can be itself a project. and could be a good usecase for plugins. so we should also add this into the plugins list."

**The ghost is a plugin already:** [plugins/mascot](plugins/mascot), four small files, the window in Swift and the pictures. It works with ph as it is, because it brings a macOS window of its own and lays it over Ghostty. With the four pieces below it would need no window, and most of its code would go.

![It speaks, an agent asks, and C-a G shows who waits](docs/pictures/plugin-row.png)

## What works today

| Part of the plugin | What it does |
|---|---|
| `feed` | ph starts it. It keeps the ghost over the window that shows this ph, says who waits, and writes `1 waiting` in the sidebar |
| `ph mascot "words"` | the ghost says them, unless somebody waits. `--hide` and `--show` too |
| `C-a G` | a popup with who waits. Enter goes there |

Tried with `python3 plugins/try.py tmp/shots` in a ph and a window of our own, with the installed ph and with the newer staging build. An agent's question was in the bubble after about 0.1 seconds.

## The four pieces

### 1. A picture that floats over all panes

**Today:** a plugin can draw in its own pane, and say words in the sidebar and the status line. Nothing of it can stand over other panes. ph refuses a floating picture from a pane: `EINVAL:ph shows only pictures placed by characters (U=1)`.

**What it needs:** one more word in the feed, beside `entry`, `status` and `row`. This form is a proposal and was not built:

```
{"op":"float","pictures":["/path/00.png","/path/02.png"],"rows":5,"text":"release needs you: may I push?","move":6}
{"op":"float","pictures":[]}
```

ph sends the pictures to each window, draws the bubble with `text` itself, keeps the place, and goes through the pictures for `move` seconds. It goes away with the feed, as an entry does. One for each plugin is enough.

**It touches a decision of yours:** a plugin gives words, and ph draws its own frame. A float is the first exception. So ph should keep hold of the size, the place, the letters and a way to hide it, and the plugin gives only pictures and words.

### 2. The mouse comes to it first

**Today:** ph gives a click to its own parts and then to the pane under it. A feed hears of no click.

**What it needs:** ph looks first whether a press is on the float, on a pixel that is not clear. It moves it itself while the button is down. The plugin hears only what came of it:

```
{"event":"pressed"}
```

**And a press must count as the person's own act.** A plugin may take the focus only after he typed in its own pane. For the ghost that has no pane, ph answers:

```
ph: the plugin mascot may take the focus, open a popup or move panes only from its own pane, once each time the person has typed there
```

That is a good rule, and the plugin does not go round it. So today a click on the ghost cannot lead to the pane that waits, and `C-a G` and Enter do it instead. If a press on the float gave the same one permission, question 3 of the owner could be a yes.

### 3. The shader knows where it is

**Today:** ph's shader paints the space between panes and blurs what is behind a popup, so it would cut a floating picture there. The macOS window lies over Ghostty and is not touched by it.

**What it needs:** nothing from a plugin. ph has placed the float, so it can give its box to the shader. The numbers for the shader are full, and one of the ways to leave the ghost alone was tried: [the proposal, part C](PROPOSAL-FOR-PH.md#c-the-shader-must-leave-it-alone).

### 4. Words from the feed

**Today:** nearly there. A feed hears at once that a pane is blocked. But who waits, in which order, and with which words is only in `ph waiting --json`, so the plugin asks for it after each event. What ph says of the Mac itself, such as a load above 100, is in that list too, but according to the protocol no event tells of it. So the plugin also asks once a minute.

**What it needs:** an event with the list whenever it changes, `{"event":"waiting","rows":[...]}`, with the rows as `ph waiting --json` has them.

## Smaller things found on the way

- **What a feed starts cannot be ended with SIGTERM.** The daemon blocks that signal and its feeds inherit it, and so do their children. The ghost stayed on the screen until the plugin used SIGKILL. For panes `src/pty.rs` clears this, and `spawn_feed` in `src/core/feed.rs` does not. This is a fault to mend for every plugin.
- **A feed cannot learn which window shows its ph,** or that one opened or closed. The plugin finds out with `lsof` and `ps`. With piece 1 nobody needs that.
- **A key can only open a view.** So "hide the ghost" is a key within the popup and not a key of its own.
- **A feed does not hear that ph rests** (no focus, on battery). The ghost stops by itself after 6 seconds instead.

## What it would save

| | Today, with its own window | With the four pieces |
|---|---|---|
| Code | the feed, and about 240 lines of Swift that are compiled at the first start | the feed, much shorter |
| At rest | about 1 to 2% of a core, since it looks ten times a second where the window is | nothing |
| Where | only Ghostty on a Mac, and only the front window of it | each terminal that ph gives pictures to |
| A click | hides the bubble | goes to the pane that waits |

## To put it on the list of plugins

Copy the folder `plugins/mascot` into `plugins/` of ph. A line for the list:

> `mascot`: a ghost over the window that says who waits for you. `ph mascot "words"`, `C-a G`. Needs macOS, Ghostty and Apple's command line tools.

I changed nothing in ph's repository, so this is yours to do.

## Not tested

A real hand on the ghost, the owner's own ph, several Ghostty windows of one Ghostty (it takes the front one, also if that shows no ph), two windows on one ph, a ph on another machine, and a real Claude or Codex.
