#!/usr/bin/env python3
"""Keep the upstream/ copies honest. Standard library + git only.

  python3 scripts/upstream.py status          # any new commits upstream since the pin?
  python3 scripts/upstream.py verify          # does each copy match its pinned commit exactly?
  python3 scripts/upstream.py record REPO SHA # write the pin for REPO into UPSTREAM.md

The pins live in the table in UPSTREAM.md (one row per folder under upstream/).
status and verify need network access to github.com; record does not.

Exit codes: status 0 = all current, 1 = new commits upstream;
verify 0 = every copy matches, 1 = a copy differs or can't be checked.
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
    r"^\| `upstream/(?P<repo>[^`]+)` \| (?P<url>https://github\.com/\S+) \| "
    r"`(?P<sha>[0-9a-f]{40})`(?P<note>[^|]*)\| (?P<date>[^|]+?) \| (?P<license>[^|]+?) \|$",
    re.M,
)


def pins():
    text = UPSTREAM_MD.read_text(encoding="utf-8")
    found = {m["repo"]: m.groupdict() for m in ROW.finditer(text)}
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


def status():
    out, behind = ["## Upstream status", ""], False
    out += ["| Copy | Pinned | Latest upstream | New commits |", "|---|---|---|---|"]
    for repo, p in pins().items():
        r = run("git", "ls-remote", p["url"], "HEAD")
        latest = r.stdout.split()[0] if r.returncode == 0 and r.stdout else None
        if latest is None:
            out.append(f"| {repo} | `{p['sha'][:7]}` | unreachable | can't tell: {r.stderr.strip()[:80]} |")
            behind = True
            continue
        if latest == p["sha"]:
            out.append(f"| {repo} | `{p['sha'][:7]}` | `{latest[:7]}` | none |")
            continue
        behind = True
        with tempfile.TemporaryDirectory() as tmp:
            run("git", "clone", "-q", "--filter=blob:none", "--no-checkout", p["url"], tmp)
            log = run("git", "log", "--oneline", "--no-decorate", f"{p['sha']}..{latest}", cwd=tmp)
        commits = log.stdout.strip().splitlines() if log.returncode == 0 else []
        listed = "<br>".join(c.replace("|", "\\|") for c in commits[:15]) or "unknown (pin not in upstream history?)"
        more = f"<br>…and {len(commits) - 15} more" if len(commits) > 15 else ""
        out.append(f"| {repo} | `{p['sha'][:7]}` | `{latest[:7]}` | {len(commits)}: {listed}{more} |")
    out += ["", "To update, ask Claude to \"update the upstream copies\", or run "
            "`scripts/update-upstream.sh` and review the diff." if behind else "All copies are current."]
    summary(out)
    return 1 if behind else 0


def verify():
    out, ok = ["## Upstream copies match their pins", ""], True
    for repo, p in pins().items():
        folder = ROOT / "upstream" / repo
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "clone"
            snap = Path(tmp) / "snap"
            snap.mkdir()
            r = run("git", "clone", "-q", "--filter=blob:none", "--no-checkout", p["url"], str(clone))
            if r.returncode == 0:
                r = run("git", "-C", str(clone), "cat-file", "-e", p["sha"] + "^{commit}")
            if r.returncode != 0:
                out.append(f"- **{repo}**: can't check: pinned commit `{p['sha'][:7]}` not reachable")
                ok = False
                continue
            archive = subprocess.run(["git", "-C", str(clone), "archive", p["sha"]], capture_output=True)
            subprocess.run(["tar", "-x", "-C", str(snap)], input=archive.stdout, check=True)
            diff = run("diff", "-rq", str(snap), str(folder))
        if diff.returncode == 0:
            out.append(f"- **{repo}**: matches `{p['sha'][:7]}` exactly")
        else:
            ok = False
            lines = diff.stdout.replace(str(snap), "pinned").replace(str(folder), "copy").splitlines()
            out.append(f"- **{repo}**: differs from `{p['sha'][:7]}` ({len(lines)} difference(s)):")
            out += [f"  - {line}" for line in lines[:20]]
    summary(out)
    return 0 if ok else 1


def release_note(repo):
    folder = ROOT / "upstream" / repo
    version_file = folder / "VERSION"
    if version_file.is_file():
        return f" (release {version_file.read_text().strip()})"
    for init in sorted(folder.glob("src/*/__init__.py")):
        m = re.search(r'__version__\s*=\s*["\']([^"\']+)', init.read_text())
        if m:
            return f" (package version {m.group(1)})"
    return ""


def record(repo, sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        sys.exit(f"Not a full commit hash: {sha}")
    text = UPSTREAM_MD.read_text(encoding="utf-8")
    for m in ROW.finditer(text):
        if m["repo"] == repo:
            today = datetime.date.today().isoformat()
            row = (f"| `upstream/{repo}` | {m['url']} | `{sha}`{release_note(repo)} | "
                   f"{today} | {m['license']} |")
            UPSTREAM_MD.write_text(text[:m.start()] + row + text[m.end():], encoding="utf-8")
            print(f"UPSTREAM.md: {repo} pinned to {sha[:7]}{release_note(repo)}, {today}")
            return 0
    sys.exit(f"No row for upstream/{repo} in UPSTREAM.md; add one by hand first.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["status"]:
        sys.exit(status())
    if args == ["verify"]:
        sys.exit(verify())
    if len(args) == 3 and args[0] == "record":
        sys.exit(record(args[1], args[2]))
    sys.exit(__doc__)
