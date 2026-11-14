#!/usr/bin/env python3
"""Repository checks for AI-Helpers. Standard library only.

  python3 scripts/check-repo.py [--base REF]

Checks:
  1. version bump   - files under plugins/ai-helpers/ changed since BASE, so the
                      version in plugin.json must have changed too
  2. plugin shape   - plugin.json and marketplace.json parse and agree; every
                      skill's frontmatter name matches its folder and has a
                      description; every agent has a name and description and
                      only refers to skills that exist
  3. upstream       - files under upstream/ changed since BASE, so UPSTREAM.md
                      must have changed too (the copies are never hand-edited)
  4. links          - relative links in Markdown files outside upstream/ point
                      at files that exist

BASE defaults to origin/main. Checks 1 and 3 need git history; they are
skipped (with a note) when BASE can't be found. Exit 0 = all pass, 1 = a
check failed.
"""
import argparse
import os
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "ai-helpers"
problems = []
notes = []


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def changed_files(base):
    """Files changed between BASE and the working tree, or None if BASE is unknown."""
    if git("rev-parse", "--verify", "--quiet", base + "^{commit}").returncode != 0:
        return None
    merge_base = git("merge-base", base, "HEAD").stdout.strip() or base
    out = git("diff", "--name-only", merge_base).stdout.splitlines()
    out += git("ls-files", "--others", "--exclude-standard").stdout.splitlines()
    return merge_base, sorted(set(out))


def as_tuple(version):
    return tuple(int(part) if part.isdigit() else 0 for part in re.split(r"[.+-]", version)[:3])


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields, text[m.end():]


def check_version_and_upstream(base):
    result = changed_files(base)
    if result is None:
        notes.append(f"SKIPPED version-bump and upstream checks: no base to compare with ('{base}' not found). "
                     "This is expected on manual and scheduled runs; on a pull request it means those checks did not run.")
        return
    merge_base, files = result
    plugin_files = [f for f in files if f.startswith("plugins/ai-helpers/")]
    if plugin_files:
        old = git("show", f"{merge_base}:plugins/ai-helpers/.claude-plugin/plugin.json")
        new_version = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())["version"]
        if old.returncode == 0:
            old_version = json.loads(old.stdout)["version"]
            if as_tuple(new_version) <= as_tuple(old_version):
                problems.append(
                    f"version bump: {len(plugin_files)} plugin file(s) changed but the version went from "
                    f"{old_version} to {new_version}; it must go up. Bump it in "
                    "plugins/ai-helpers/.claude-plugin/plugin.json"
                )
    upstream_files = [f for f in files if f.startswith("upstream/")]
    if upstream_files and "UPSTREAM.md" not in files:
        problems.append(
            f"upstream: {len(upstream_files)} file(s) under upstream/ changed but UPSTREAM.md "
            "didn't; refresh with scripts/update-upstream.sh and record the commit"
        )


def check_plugin_shape():
    try:
        manifest = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    except (OSError, json.JSONDecodeError) as e:
        problems.append(f"plugin shape: manifest unreadable: {e}")
        return
    for key in ("name", "version", "description"):
        if not manifest.get(key):
            problems.append(f"plugin shape: plugin.json has no '{key}'")
    entries = {p.get("name"): p for p in market.get("plugins", [])}
    entry = entries.get(manifest.get("name"))
    if not entry:
        problems.append(f"plugin shape: marketplace.json has no entry named '{manifest.get('name')}'")
    elif not (ROOT / entry.get("source", "")).joinpath(".claude-plugin", "plugin.json").is_file():
        problems.append(f"plugin shape: marketplace source '{entry.get('source')}' has no plugin.json")

    skills = set()
    for skill_md in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        folder = skill_md.parent.name
        skills.add(folder)
        fields, _ = frontmatter(skill_md)
        if fields is None:
            problems.append(f"plugin shape: skills/{folder}/SKILL.md has no frontmatter")
            continue
        if fields.get("name") != folder:
            problems.append(f"plugin shape: skills/{folder} has name '{fields.get('name')}', expected '{folder}'")
        if not fields.get("description"):
            problems.append(f"plugin shape: skills/{folder} has no description")
    for folder in sorted(p.name for p in (PLUGIN / "skills").iterdir() if p.is_dir()):
        if folder not in skills:
            problems.append(f"plugin shape: skills/{folder}/ has no SKILL.md")

    for agent in sorted((PLUGIN / "agents").glob("*.md")):
        fields, body = frontmatter(agent)
        if fields is None:
            problems.append(f"plugin shape: agents/{agent.name} has no frontmatter")
            continue
        if fields.get("name") != agent.stem:
            problems.append(f"plugin shape: agents/{agent.name} has name '{fields.get('name')}', expected '{agent.stem}'")
        if not fields.get("description"):
            problems.append(f"plugin shape: agents/{agent.name} has no description")
        for ref in re.findall(r"ai-helpers:([a-z0-9-]+)", body):
            if ref not in skills:
                problems.append(f"plugin shape: agents/{agent.name} refers to missing skill '{ref}'")

    # Skills that tell Claude to use another skill by its backticked name
    for skill_md in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        text = skill_md.read_text(encoding="utf-8")
        for ref in re.findall(r"`([a-z]+(?:-[a-z]+)+)` skill", text):
            if ref not in skills:
                problems.append(f"plugin shape: skills/{skill_md.parent.name} refers to missing skill '{ref}'")


def check_links():
    tracked = git("ls-files", "*.md").stdout.splitlines()
    if not tracked:  # not a git checkout: fall back to the filesystem
        tracked = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*.md")]
    for rel in tracked:
        if rel.startswith("upstream/"):
            continue
        path = ROOT / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue  # http(s), mailto, in-page anchors
            target = target.split("#", 1)[0]
            if target and not (path.parent / target).exists():
                problems.append(f"links: {rel} links to '{target}', which doesn't exist")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()
    check_version_and_upstream(args.base)
    check_plugin_shape()
    check_links()
    for n in notes:
        print("note: " + n)
        if os.environ.get("GITHUB_ACTIONS"):
            print("::warning::" + n)
    if problems:
        print("Repo checks failed:")
        for p in problems:
            print("  - " + p)
        sys.exit(1)
    if notes:
        print("Repo checks passed: plugin shape, links. Version bump and upstream were SKIPPED (see note).")
    else:
        print("Repo checks passed: version bump, plugin shape, upstream, links.")


if __name__ == "__main__":
    main()
