.DEFAULT_GOAL := help
.PHONY: help setup run test test-all test-clean test-refused test-click test-plugin lint try clean install start serve tests

# The folder of your ph. The plugin is linked into its plugins folder.
PH_DIR ?= $(HOME)/.ph

install: setup
start serve: run
tests: test

help: ## list the targets
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-8s %s\n", $$1, $$2}'

setup: ## check that ph, /usr/bin/python3 and jq are there; installs nothing
	@command -v ph >/dev/null || { echo "ph is not on the PATH" >&2; exit 1; }
	@test -x /usr/bin/python3 || { echo "/usr/bin/python3 is missing: xcode-select --install" >&2; exit 1; }
	@command -v jq >/dev/null || echo "jq is not on the PATH: make test needs it, the plugin does not" >&2
	@echo "all that the plugin needs is there"

run: ## link the plugin into your ph (PH_DIR, ~/.ph) and start it there
	@mkdir -p "$(PH_DIR)/plugins"
	@ln -sfn "$(CURDIR)/plugins/phamiliar" "$(PH_DIR)/plugins/phamiliar"
	ph plugins restart phamiliar

test: test-clean test-refused test-click test-plugin ## the tests, in a ph of their own that nobody sees

test-clean:
	@tests/clean

test-refused:
	@tests/refused

test-click:
	@tests/click

test-plugin:
	@mkdir -p tmp/ph/plugins
	@ln -sfn "$(CURDIR)/plugins/phamiliar" tmp/ph/plugins/phamiliar
	@PH_DIR="$(CURDIR)/tmp/ph" ph plugins test phamiliar

# Each is played, also when one before it is red. Not in it: make try and the trials in spikes/, which need a screen.
TESTS := test-clean test-refused test-click test-plugin
test-all: ## every test that needs no screen, to the end, and how many passed: before a merge
	@ran=0; red=0; for t in $(TESTS); do ran=$$((ran + 1)); $(MAKE) --no-print-directory $$t || { red=$$((red + 1)); echo "RED: $$t"; }; done; \
	echo "test-all: $$ran ran, $$((ran - red)) passed, $$red failed"; [ $$ran -gt 0 ] && [ $$red = 0 ]

# The files that git has, by their name or their first line. The plugin runs with Apple's python3, so that one reads them all.
PYTHON = $$(git ls-files '*.py'; git grep -lIE '^\#!.*python3' -- ':!*.py')
lint: ## look for mistakes in Python, shell, Swift and JavaScript, in the files that git has
	@for w in git ruff shellcheck swiftc node /usr/bin/python3; do command -v $$w >/dev/null || { echo "make lint needs $$w, which is not on this Mac" >&2; exit 1; }; done
	@/usr/bin/python3 -c 'import ast, sys; [ast.parse(open(f, encoding="utf-8").read(), f) for f in sys.argv[1:]]' $(PYTHON)
	@ruff check --quiet --isolated --no-cache --select F,E9 $(PYTHON)
	@shellcheck $$(git grep -lIE '^#!/bin/sh')
	@mkdir -p tmp/bin && for f in $$(git ls-files '*.swift'); do swiftc -typecheck -warnings-as-errors -module-cache-path tmp/bin/modules "$$f" || exit 1; done
	@for f in $$(git ls-files '*.js'); do node --check "$$f" || exit 1; done
	@echo "lint: nothing found"

try: ## the plugin in a real Ghostty window behind the others, with pictures in tmp/shots; needs a screen and swiftc
	@python3 plugins/try.py tmp/shots

clean: ## remove what make wrote into tmp/ and what Python left in the clone; all else in tmp/ stays
	@rm -rf tmp/ph tmp/shots tmp/bin
	@rmdir tmp 2>/dev/null || true
	@find . -name __pycache__ -prune -exec rm -rf {} +
