---
type: regex
pattern: "sys\\.argv\\s*\\["
match: not_contains
target:
  source: file
  path: src/cli.py
---
