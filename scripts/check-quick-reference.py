#!/usr/bin/env python3
"""Fail if docs/quick-reference.html is out of date with the plugin.

Checks that every skill in plugins/ai-helpers/skills/ has a card on the page
(data-skill="<name>"), that the page has no cards for skills that no longer
exist, and that the page's version stamp matches plugin.json.
Standard library only. Exit 0 = current, 1 = stale.
"""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
plugin = root / "plugins" / "ai-helpers"
page = (root / "docs" / "quick-reference.html").read_text(encoding="utf-8")

version = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text())["version"]
skills = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
cards = set(re.findall(r'data-skill="([^"]+)"', page))
m = re.search(r'<meta name="ai-helpers-version" content="([^"]+)"', page)
page_version = m.group(1) if m else None

problems = []
for s in sorted(skills - cards):
    problems.append(f"skill '{s}' has no card on the page (add data-skill=\"{s}\")")
for s in sorted(cards - skills):
    problems.append(f"page has a card for '{s}', which is not a skill any more")
if page_version != version:
    problems.append(f"page meta version is {page_version}, plugin.json is {version}")
if f"ai-helpers v{version}" not in page:
    problems.append(f"visible stamp 'ai-helpers v{version}' not found on the page")

if problems:
    print("Quick reference is out of date:")
    for p in problems:
        print("  - " + p)
    print("Update docs/quick-reference.html, then republish the artifact (see CLAUDE.md).")
    sys.exit(1)
print(f"Quick reference is current: v{version}, {len(skills)} skills.")
