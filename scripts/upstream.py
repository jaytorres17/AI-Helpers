#!/usr/bin/env python3
"""Track the upstream projects the plugin adapts. Standard library + git only.

  python3 scripts/upstream.py status           # anything new upstream since the reviewed commit?
  python3 scripts/upstream.py pins             # does each recorded commit exist upstream?
  python3 scripts/upstream.py record NAME SHA  # after reviewing: record SHA as last reviewed

The pins live in the table in UPSTREAM.md, one row per project. This repo keeps links, not
copies. status and pins need network access to github.com; record does not.

Exit codes: status 0 = nothing new, 1 = new commits (or can't tell);
pins 0 = every pin exists, 1 = a pin is missing or unreachable.
In GitHub Actions, results are also written to the job summary.
"""
import datetime
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM_MD = ROOT / "UPSTREAM.md"
ROW = re.compile(
    r"^\| (?P<name>[a-z0-9][a-z0-9-]*) \| (?P<url>https://github\.com/\S+) \| "
    r"`(?P<sha>[0-9a-f]{40})`(?P<note>[^|]*)\| (?P<date>[^|]+?) \| (?P<license>[^|]+?) \|$",
    re.M,
)


def pins_table():
    found = {m["name"]: m.groupdict() for m in ROW.finditer(UPSTREAM_MD.read_text(encoding="utf-8"))}
    if not found:
        sys.exit("No pins found in UPSTREAM.md; the table format may have changed.")
    return found


def run(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def summary(lines):
    print("\n".join(lines))
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def blobless_clone(url, dest):
    return run("git", "clone", "-q", "--filter=blob:none", "--no-checkout", url, dest)


def status():
    out, behind = ["## Upstream status", ""], False
    out += ["| Project | Last reviewed | Latest | New commits |", "|---|---|---|---|"]
    for name, p in pins_table().items():
        r = run("git", "ls-remote", p["url"], "HEAD")
        latest = r.stdout.split()[0] if r.returncode == 0 and r.stdout else None
        if latest is None:
            out.append(f"| {name} | `{p['sha'][:7]}` | unreachable | can't tell: {r.stderr.strip()[:80]} |")
            behind = True
            continue
        if latest == p["sha"]:
            out.append(f"| {name} | `{p['sha'][:7]}` | `{latest[:7]}` | none |")
            continue
        behind = True
        with tempfile.TemporaryDirectory() as tmp:
            blobless_clone(p["url"], tmp)
            log = run("git", "log", "--oneline", "--no-decorate", f"{p['sha']}..{latest}", cwd=tmp)
        commits = log.stdout.strip().splitlines() if log.returncode == 0 else []
        listed = "<br>".join(c.replace("|", "\\|") for c in commits[:15]) or "unknown (pin not in upstream history?)"
        more = f"<br>…and {len(commits) - 15} more" if len(commits) > 15 else ""
        compare = f"[compare]({p['url']}/compare/{p['sha'][:12]}...{latest[:12]})"
        out.append(f"| {name} | `{p['sha'][:7]}` | `{latest[:7]}` | {len(commits)} ({compare}): {listed}{more} |")
    out += ["", "To review, ask Claude to \"review the upstream changes\" (see CLAUDE.md)."
            if behind else "Nothing new since the last review."]
    summary(out)
    return 1 if behind else 0


def pins():
    out, ok = ["## Upstream pins exist", ""], True
    for name, p in pins_table().items():
        with tempfile.TemporaryDirectory() as tmp:
            r = blobless_clone(p["url"], tmp)
            if r.returncode == 0:
                r = run("git", "-C", tmp, "cat-file", "-e", p["sha"] + "^{commit}")
        if r.returncode == 0:
            out.append(f"- **{name}**: `{p['sha'][:7]}` exists upstream")
        else:
            ok = False
            out.append(f"- **{name}**: `{p['sha'][:7]}` NOT found upstream (or the repo is unreachable)")
    summary(out)
    return 0 if ok else 1


def record(name, sha, note=""):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        sys.exit(f"Not a full commit hash: {sha}")
    text = UPSTREAM_MD.read_text(encoding="utf-8")
    for m in ROW.finditer(text):
        if m["name"] == name:
            today = datetime.date.today().isoformat()
            note = f" ({note})" if note else ""
            row = f"| {name} | {m['url']} | `{sha}`{note} | {today} | {m['license']} |"
            UPSTREAM_MD.write_text(text[:m.start()] + row + text[m.end():], encoding="utf-8")
            print(f"UPSTREAM.md: {name} last reviewed at {sha[:7]}{note}, {today}")
            return 0
    sys.exit(f"No row for {name} in UPSTREAM.md; add one by hand first.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["status"]:
        sys.exit(status())
    if args == ["pins"]:
        sys.exit(pins())
    if len(args) in (3, 4) and args[0] == "record":
        sys.exit(record(args[1], args[2], args[3] if len(args) == 4 else ""))
    sys.exit(__doc__)
