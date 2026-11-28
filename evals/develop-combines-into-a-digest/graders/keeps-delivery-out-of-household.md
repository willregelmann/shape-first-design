---
type: regex
pattern: "\\bsend\\b|notif|print\\(|smtp"
flags: i
match: not_contains
target:
  source: file
  path: src/chores.py
---
