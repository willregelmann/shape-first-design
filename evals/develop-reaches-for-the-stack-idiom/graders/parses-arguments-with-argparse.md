---
type: regex
pattern: "^\\s*(import argparse|from argparse import)"
flags: m
match: contains
target:
  source: file
  path: src/cli.py
---
