---
name: test-summary
description: Run the tests and summarise any failures. Use after a code change.
argument-hint: "[test file]"
allowed-tools: Bash(python -m pytest *)
---

Run `python -m pytest -q $ARGUMENTS`.

Then reply in this format:

1. The last line of the pytest output, such as `16 passed`.
2. For each failing test: its name, its file and line, and the error in one sentence.

Don't change any file. Don't try to fix a failure.
