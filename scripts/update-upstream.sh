#!/usr/bin/env bash
# Refresh the snapshots under upstream/ from their public GitHub repositories.
#
#   scripts/update-upstream.sh                 # both repos, latest commit on the default branch
#   scripts/update-upstream.sh <repo> <commit> # one repo, a specific commit
#
# It only downloads and copies files; it runs nothing from the downloaded repos.
# It records the new commit in UPSTREAM.md. Afterwards, review `git diff` and commit.
set -euo pipefail

OWNER="ChiefGyk3D"
REPOS=(department-of-internal-arguments scrum-around-and-find-out)

root="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

update_one() {
  local repo="$1" ref="${2:-}"
  echo "==> $repo ${ref:-(latest)}"
  if [[ -n "$ref" ]]; then
    git clone --quiet "https://github.com/$OWNER/$repo.git" "$work/$repo"
    git -C "$work/$repo" checkout --quiet "$ref"
  else
    git clone --quiet --depth 1 "https://github.com/$OWNER/$repo.git" "$work/$repo"
  fi
  local sha
  sha="$(git -C "$work/$repo" rev-parse HEAD)"
  rm -rf "$root/upstream/$repo"
  mkdir -p "$root/upstream/$repo"
  git -C "$work/$repo" archive HEAD | tar -x -C "$root/upstream/$repo"
  python3 "$root/scripts/upstream.py" record "$repo" "$sha"
}

if [[ $# -ge 1 ]]; then
  update_one "$1" "${2:-}"
else
  for r in "${REPOS[@]}"; do update_one "$r"; done
fi
