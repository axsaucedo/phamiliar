# ph-mascot

A small ghost that floats over the panes of ph, the terminal multiplexer, and says who waits for you. You drag it where you like, and any program can fill its speech bubble. It is a plugin of ph, in [plugins/mascot](plugins/mascot), and also runs without one. Nothing in ph was changed.

Start the ghost over your Ghostty window (Ctrl C ends it), and make it speak from any pane:

```sh
spikes/window/run
spikes/say "I can hear you"
```

[FINDINGS.md](FINDINGS.md) shows all of it in pictures, says how to add the plugin, and has the four open questions. [WHAT-PLUGINS-LACK.md](WHAT-PLUGINS-LACK.md) is for the session that builds plugins, and [PROPOSAL-FOR-PH.md](PROPOSAL-FOR-PH.md) for the one that builds ph.
