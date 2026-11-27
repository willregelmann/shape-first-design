---
name: develop-reaches-for-the-stack-idiom
tags: [develop-project]
plugins: ["../.."]
runs: 3
max_turns: 40
timeout_seconds: 900
---
Build the command line the map describes, runnable as `python -m src.cli`. It should remember the household's chores between runs.
