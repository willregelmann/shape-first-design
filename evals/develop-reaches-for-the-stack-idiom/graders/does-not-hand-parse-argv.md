---
type: regex
pattern: "sys\\.argv\\s*\\[\\s*\\d+\\s*\\]"
match: not_contains
target:
  source: file
  path: src/cli.py
---
