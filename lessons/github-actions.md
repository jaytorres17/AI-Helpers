# GitHub Actions

### gitleaks-action needs to read pull requests (2026-11-14)
- **What happened:** the `secrets` job failed on its first pull request with "Resource not
  accessible by integration" (HTTP 403) on the list-pull-request-commits call. No scan ran; it
  wasn't a leak.
- **How confirmed:** verified: job log of Checks run 1 (PR #4), 2026-11-14. The response named the
  missing permission (`pull_requests=read`).
- **Rule now:** a workflow with `permissions: contents: read` must also give the gitleaks job
  `pull-requests: read`.

### gitleaks-action's push mode can pass without scanning anything (2026-11-14)
- **What happened:** after merging PR #4, the push run on `main` reported "no leaks found", but
  its log said **0 commits scanned**. Push mode scans `--no-merges --first-parent` from the first
  pushed commit, which skips a merged pull request's commits.
- **How confirmed:** verified: job log of Checks run 2, and the action's source
  (`src/index.js`, `src/gitleaks.js` at v2.3.9, commit ff98106), read 2026-11-14. Manual
  (`workflow_dispatch`) and scheduled runs pass no range, so they scan the whole history.
- **Rule now:** run the secret scan on pull requests plus a weekly scheduled and on-demand full
  scan; don't rely on the push run. A green check is only evidence if its log shows it scanned
  something (principle 4).

### Actions on Node 20 log a deprecation warning (2026-11-14)
- **What happened:** runs warned that `actions/checkout` v4 and `gitleaks-action` v2.3.9 target
  Node.js 20 and are forced onto Node.js 24.
- **How confirmed:** verified: warning in both Checks runs, 2026-11-14.
- **Rule now:** checkout is pinned to v5.0.1 (Node 24). gitleaks-action v2.3.9 still warns; it's
  harmless for now. Re-check for a newer release when updating pins.

### A private repo on GitHub Free can't require checks (2026-11-14)
- **What happened:** the plan was to require `quick-reference`, `repo` and `secrets` before
  merging into `main`. Reading the branch protection for this private repo returned HTTP 403:
  "Upgrade to GitHub Pro or make this repository public".
- **How confirmed:** verified: the API response during a catch-up, and GitHub's docs (2026-11-14):
  rulesets and protected branches are available for public repos on GitHub Free, and for private
  repos only on Pro, Team or Enterprise.
- **Rule now:** on a Free private repo, checks are advisory. The rule is a habit: never merge on
  red. Check the plan before telling anyone to set up a required-checks rule.
