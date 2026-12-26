# ph-mascot

A trial of a small ghost that floats over the panes of ph, the terminal multiplexer. You drag it where you like, and any program can fill its speech bubble. Nothing in ph was changed. Two ways work today: a small macOS window over Ghostty, and a wrapper round ph.

Start the ghost over your Ghostty window (Ctrl C ends it), and make it speak from any pane:

```sh
spikes/window/run
spikes/say "I can hear you"
```

[FINDINGS.md](FINDINGS.md) shows all of it in pictures and has the four open questions. [PROPOSAL-FOR-PH.md](PROPOSAL-FOR-PH.md) is for the session that builds it into ph.
