.DEFAULT_GOAL := help
.PHONY: help setup run window test try film clean install start serve tests

# The folder of your ph. The plugin is linked into its plugins folder.
PH_DIR ?= $(HOME)/.ph

install: setup
start serve: run
tests: test

help: ## list the targets
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-8s %s\n", $$1, $$2}'

setup: ## check that ph, swiftc, /usr/bin/python3 and jq are there; installs nothing
	@command -v ph >/dev/null || { echo "ph is not on the PATH" >&2; exit 1; }
	@test -x /usr/bin/swiftc || { echo "/usr/bin/swiftc is missing: xcode-select --install" >&2; exit 1; }
	@test -x /usr/bin/python3 || { echo "/usr/bin/python3 is missing: xcode-select --install" >&2; exit 1; }
	@command -v jq >/dev/null || echo "jq is not on the PATH: make test needs it, the plugin does not" >&2
	@echo "all that the plugin needs is there"

run: ## link the plugin into your ph (PH_DIR, ~/.ph) and start it there
	@mkdir -p "$(PH_DIR)/plugins"
	@ln -sfn "$(CURDIR)/plugins/phamiliar" "$(PH_DIR)/plugins/phamiliar"
	ph plugins restart phamiliar

window: ## the ghost without ph, over the front window of Ghostty; Ctrl C ends it
	@spikes/window/run

test: ## the plugin's own test, in a ph of its own that nobody sees
	@tests/clean
	@tests/refused
	@mkdir -p tmp/ph/plugins
	@ln -sfn "$(CURDIR)/plugins/phamiliar" tmp/ph/plugins/phamiliar
	@PH_DIR="$(CURDIR)/tmp/ph" ph plugins test phamiliar

try: ## the plugin in a real Ghostty window behind the others, with a film; needs a screen and ffmpeg
	@python3 plugins/try.py tmp/shots

film: ## draw docs/film.svg again from what the commands really print
	@python3 docs/film.py

clean: ## remove what make wrote into tmp/ and what Python left in the clone; all else in tmp/ stays
	@rm -rf tmp/ph tmp/shots tmp/bin tmp/p tmp/film
	@rmdir tmp 2>/dev/null || true
	@find . -name __pycache__ -prune -exec rm -rf {} +
