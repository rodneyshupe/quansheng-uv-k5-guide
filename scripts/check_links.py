#!/usr/bin/env python3
"""Fail if a prepared Markdown file links to a heading ID that doesn't exist."""
import re
import sys

ids, links = set(), []
for path in sys.argv[1:]:
    text = open(path).read()
    ids |= set(re.findall(r"\{#([^}\s]+)\}", text))
    links += [(path, t) for t in re.findall(r"\]\(#([^)\s]+)\)", text)]
bad = [(p, t) for p, t in links if t not in ids]
for p, t in bad:
    print(f"{p}: broken link #{t}", file=sys.stderr)
print(f"checked {len(links)} internal links, {len(bad)} broken")
sys.exit(1 if bad else 0)
