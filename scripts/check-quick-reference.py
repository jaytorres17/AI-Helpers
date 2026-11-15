#!/usr/bin/env python3
"""Fail if docs/quick-reference.html is out of date with the plugin.

  python3 scripts/check-quick-reference.py           # check (CI runs this)
  python3 scripts/check-quick-reference.py --stamp   # after reviewing the page: record it

Checks:
  1. cards        - every skill in plugins/ai-helpers/skills/ has a card
                    (data-skill="<name>"), and no card is for a skill that's gone
  2. version      - the page's version stamp matches plugin.json
  3. reviewed     - each skill's files are unchanged since the page was last reviewed
                    (per-skill fingerprints in <meta name="ai-helpers-reviewed">, covering
                    every file in the skill's folder, not only SKILL.md).
                    A skill whose behaviour changed may need its card updated even
                    when its name and the version didn't change.
  4. build id     - the page's build ID matches its own content, so the ID shown in
                    the footer identifies exactly this version of the page. Compare it
                    with the live artifact's footer to know the published page is current.

--stamp rewrites the fingerprints and the build ID. Run it only after reading the
changed skills and updating their cards (or deciding no change is needed).
Standard library only. Exit 0 = current, 1 = stale.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "ai-helpers"
PAGE = ROOT / "docs" / "quick-reference.html"
PLACEHOLDER = "--------"

REVIEWED_RE = re.compile(r'<meta name="ai-helpers-reviewed" content="([^"]*)">')
BUILD_META_RE = re.compile(r'<meta name="ai-helpers-build" content="([^"]*)">')
BUILD_SHOWN_RE = re.compile(r'(Build <strong class="build">)([^<]*)(</strong>)')


def skill_fingerprints():
    """One hash per skill, over every file in its folder (a skill can be split across files)."""
    prints = {}
    for skill_md in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        folder = skill_md.parent
        h = hashlib.sha256()
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            h.update(path.relative_to(folder).as_posix().encode("utf-8") + b"\0")
            h.update(path.read_bytes().replace(b"\r\n", b"\n") + b"\0")
        prints[folder.name] = h.hexdigest()[:8]
    return prints


def encode(prints):
    return ",".join(f"{name}:{h}" for name, h in sorted(prints.items()))


def decode(text):
    out = {}
    for item in filter(None, text.split(",")):
        name, _, h = item.partition(":")
        out[name] = h
    return out


def build_id(page):
    """Hash of the page with both build-ID spots blanked, so the ID can live inside it."""
    blank = BUILD_META_RE.sub(f'<meta name="ai-helpers-build" content="{PLACEHOLDER}">', page)
    blank = BUILD_SHOWN_RE.sub(lambda m: m.group(1) + PLACEHOLDER + m.group(3), blank)
    return hashlib.sha256(blank.replace("\r\n", "\n").encode("utf-8")).hexdigest()[:8]


def stamp():
    page = PAGE.read_text(encoding="utf-8")
    for regex, name in ((REVIEWED_RE, "ai-helpers-reviewed"), (BUILD_META_RE, "ai-helpers-build"),
                        (BUILD_SHOWN_RE, 'footer "Build <strong class="build">"')):
        if not regex.search(page):
            sys.exit(f"The page has no {name} marker; add it before stamping.")
    page = REVIEWED_RE.sub(f'<meta name="ai-helpers-reviewed" content="{encode(skill_fingerprints())}">', page)
    bid = build_id(page)
    page = BUILD_META_RE.sub(f'<meta name="ai-helpers-build" content="{bid}">', page)
    page = BUILD_SHOWN_RE.sub(lambda m: m.group(1) + bid + m.group(3), page)
    PAGE.write_text(page, encoding="utf-8")
    print(f"Stamped: build {bid}, {len(skill_fingerprints())} skills recorded as reviewed.")
    print("Next: republish the artifact to the same link (see CLAUDE.md) and check its footer says "
          f"Build {bid}.")


def check():
    page = PAGE.read_text(encoding="utf-8")
    version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())["version"]
    prints = skill_fingerprints()
    skills = set(prints)
    cards = set(re.findall(r'data-skill="([^"]+)"', page))
    problems = []

    for s in sorted(skills - cards):
        problems.append(f"skill '{s}' has no card on the page (add data-skill=\"{s}\")")
    for s in sorted(cards - skills):
        problems.append(f"page has a card for '{s}', which is not a skill any more")

    m = re.search(r'<meta name="ai-helpers-version" content="([^"]+)">', page)
    if (m.group(1) if m else None) != version:
        problems.append(f"page meta version is {m.group(1) if m else None}, plugin.json is {version}")
    if f"ai-helpers v{version}" not in page:
        problems.append(f"visible stamp 'ai-helpers v{version}' not found on the page")

    r = REVIEWED_RE.search(page)
    reviewed = decode(r.group(1)) if r else {}
    changed = sorted(s for s in skills & set(reviewed) if reviewed[s] != prints[s])
    unreviewed = sorted(skills - set(reviewed))
    if not r:
        problems.append("page has no ai-helpers-reviewed marker")
    if changed:
        problems.append("skills changed since the page was last reviewed: " + ", ".join(changed)
                        + ". Read them, update their cards if what they do changed, then run --stamp")
    if unreviewed and r:
        problems.append("skills never reviewed against the page: " + ", ".join(unreviewed))

    b = BUILD_META_RE.search(page)
    shown = BUILD_SHOWN_RE.search(page)
    expected = build_id(page)
    if not b or not shown:
        problems.append("page has no build ID (meta ai-helpers-build and the footer 'Build' line)")
    elif b.group(1) != expected or shown.group(2) != expected:
        problems.append(f"build ID is stale (page says {b.group(1)}, content is {expected}): "
                        "the page was edited after its last --stamp")

    if problems:
        print("Quick reference is out of date:")
        for p in problems:
            print("  - " + p)
        print("Fix the page, run `python3 scripts/check-quick-reference.py --stamp`, "
              "then republish the artifact (see CLAUDE.md).")
        return 1
    print(f"Quick reference is current: v{version}, {len(skills)} skills, build {expected}.")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--stamp"]:
        stamp()
    elif sys.argv[1:]:
        sys.exit(__doc__)
    else:
        sys.exit(check())
