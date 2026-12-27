# phamiliar

A small ghost that floats over the panes of ph, a terminal multiplexer for agents, and says who waits for you. You drag it where you like, and any program can fill its speech bubble. It needs macOS and Ghostty.

![It speaks, an agent asks, and C-a G shows who waits](docs/pictures/plugin-row.png)

As a plugin of ph, from a checkout of this repository:

```sh
mkdir -p ~/.ph/plugins && ln -s "$PWD/plugins/phamiliar" ~/.ph/plugins/phamiliar
ph plugins restart phamiliar
ph phamiliar "I can hear you"
```

`C-a G` lists who waits, and Enter goes there. Without ph it runs over any Ghostty window: `spikes/window/run` starts it, Ctrl C ends it, and `spikes/say "words"` makes it speak.

[docs/findings.md](docs/findings.md) shows the five ways that were tried, in pictures. [docs/floating-in-ph.md](docs/floating-in-ph.md) is the next step: ph floats the ghost itself.
