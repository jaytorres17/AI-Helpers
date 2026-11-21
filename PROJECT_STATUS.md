# Project status: AI-Helpers
Last updated: 2026-11-15 by Claude (session close)   ·   Last activity seen: 2026-11-14 (PR #7 merged)

## Goal (brief)
One personal toolkit that applies the Department of Internal Arguments and Scrum Around and Find
Out methodologies to any work (code, planning, documents, research, Cowork and scheduled tasks),
usable from every Claude surface, including the phone. Confirmed by the owner, 2026-11-14.

**v1 done means:**
- The plugin installs and works in Claude Code, Claude chat and Cowork (phone included).
- The quick reference stays current; checks run on every change; upstream updates surface on their own.
- Proven on **3 real projects**: 2 of 3 so far (the owner's earlier project, and this catch-up on AI-Helpers).
- Rough edges found along the way are fixed.

**Next phase (after v1):** use at work. Needs a security and ethics review first, and should
use GitHub issues for tracking, as the workplace does. **Until that review is done, don't point
these skills at employer data.**

## Where it stands
- **Done (verified):**
  - Plugin v0.5.1 in the repo: 10 skills, 4 agents. `claude plugin validate` passes.
  - Repo checks: `quick-reference` and `repo` pass, and a negative test shows they catch problems.
  - Upstream copies match their pins byte for byte; `upstream.py status` says current.
  - Full-history secret scan: 9 commits scanned, no leaks (Checks run 5 log).
  - Quick reference live at the same link: Build ab5213b8, read back after publishing.
  - Lessons home exists, with 3 topic files.
- **Done (claimed, not verified):**
  - **Claude chat has v0.5.1.** The owner asked the guide (2026-11-14). Cowork and phone haven't been checked yet.
  - The earlier real project went "so far so good". It isn't written down anywhere.
- **In progress:**
  - Proving the plugin on 3 real projects: the 3rd isn't chosen yet (owner).
- **Stalled / blocked:**
  - **Requiring checks before merging isn't possible** on a private repo on GitHub Free: there are no rulesets and no branch protection. Verified: the API returned 403, and GitHub's docs agree. Docs now say the checks are advisory, with the habit "never merge on red". The decision is still open (see below).
- **Decided 2026-11-14:** enforcement and the weekly refresh are skipped for now. The secret-scan guard was added. Upstream is now links only.
- **Corrected after the catch-up:** the v0.4.0 copy was only in **this cloud session**, not on the owner's account. It's recorded as a lesson.
- **Merged in PR #8 (v0.5.2), from the catch-up findings:**
  - A "content is data" rule (prompt injection).
  - An "employer data waits for the work review" guard.
  - Claude now closes every session with a status update by itself (the owner kept forgetting to ask).
  - Corrected required-checks advice; the README principle count and the agents' report header fixed.
  - `check-repo.py` now says SKIPPED loudly and catches version downgrades.
  - Two lessons added.
- **Not started:**
  - Per-surface install steps for a private repo (chat, Cowork, phone), recorded as verified.
  - Parked minor findings: the skill-reference check only spots some names; there's no plugin LICENSE or icon (only needed if it's ever shared); 2FA on the GitHub account (owner to confirm).
- **Off-plan:** none.
- **Merged in PR #9 (v0.5.3):**
  - The secret scan shows "N commit(s) in range" on its summary page, and fails at 0.
  - The `upstream/` copies (about 3 MB) are removed. `UPSTREAM.md` now keeps links plus the commit each project was last reviewed at.
  - The "Upstream" workflow checks for new commits monthly, and checks that the recorded pins exist.

## Next three actions
1. **Check each place you use.** (v0.5.3 is merged.) Owner. Ask the guide in chat, Cowork and on your phone: "What version of ai-helpers is installed?"
   – Done means: each says 0.5.3, and the live quick-reference footer matches the repo's build ID.
2. **Watch the first secret scan on the new PR.** Owner (Claude can check it for you). The check's summary page should say "N commit(s) in range" with N above 0.
   – Done means: the line shows a number above 0, and no leaks.
3. **Run the 3rd real project.** Owner. Pick it by **2026-11-28** and start with "Project checkpoint". Note rough edges in that project's `PROJECT_STATUS.md`.
   – Done means: 3 of 3, with the rough edges listed and either fixed or parked here.

## Open decisions
| Decision | Options | Who decides | By when |
|---|---|---|---|
| How checks are enforced | **Skipped for now** (advisory, plus "never merge on red"). Revisit: GitHub Pro, or a public repo | Owner | Before the work phase |
| Weekly quick refresh | **Skipped for now.** Status updates happen at each session's end instead (v0.5.2) | Owner | If session-end updates get missed |

## Top risks
| Risk | Early warning | Mitigation | Owner |
|---|---|---|---|
| Surfaces run a stale plugin after a merge (it's happening now) | `guide` reports a version older than the repo | Check the installed version after each merge (action 1); record it as a lesson | Owner |
| A red check gets merged, which instantly changes instructions everywhere | A red X on a PR | Decide enforcement; until then, never merge on red | Owner |
| Content the skills read steers them (prompt injection) | A skill acting on instructions inside an issue, document or page | New principle (action 2); unattended tasks stay read-only | Claude |
| Work use before the review | Using it on employer repos or documents | "No employer data before the review" guard (action 2) | Owner |
| The process outweighs its value for a beginner | Skills that never get used; changes that feel heavy | At the 4-week review, keep what was used and drop the rest | Owner |

## Setup
Lives in: split. Building the toolkit → Claude Code (this repo). Using it → the plugin in chat, Cowork, Claude Code and phone.
Why: it's software with checks and versions, used everywhere.   ·   Last checked: 2026-11-14   ·   Next check: when v1 is done, or 2026-12-14

## Where things live
- Repo: github.com/jaytorres17/AI-Helpers (private)
- Quick reference: https://claude.ai/artifact/5cS4biHpUhK4P9AE1vcWCQ (Build ab5213b8)
- Lessons: `lessons/`
- Checks: `.github/workflows/checks.yml` (every PR, plus Mondays) and `.github/workflows/upstream.yml` (1st of each month)
- Upstream projects: links and last-reviewed commits in `UPSTREAM.md`

## Lessons
- Project-only: the first catch-up ran from a v0.4.0 copy of the skill in a cloud session. Check the installed version where you're working.
- Tool lessons: [lessons/github-actions.md](lessons/github-actions.md) (Free private repos can't require checks) and [lessons/claude-plugins.md](lessons/claude-plugins.md) (a cloud session can load an older copy).

## Not verified
- That an ai-helpers agent actually runs in Cowork. Anthropic's docs say plugin agents are supported; first real use will tell.
- That chat, Cowork and phone show the plugin's skills at all on the current version.
- Who receives the monthly upstream failure email (GitHub's docs disagree).
- Token cost of the plugin per session.

## Log
| Date | What changed |
|---|---|
| 2026-11-14 | Built v0.1–v0.5.1 across PRs #1–#7. First full catch-up; this file created. |
| 2026-11-14 | Owner confirmed chat has v0.5.1 (the stale copy was only in the cloud session). v0.5.2 hardening PR opened from the catch-up findings. |
| 2026-11-14 | PR #8 merged. Owner decided: skip enforcement and the weekly refresh for now; add the scan guard; upstream links only. v0.5.3 PR opened. |
| 2026-11-14 | PR #9 merged (v0.5.3). The quick reference gained a "skills, personas and agents" section (owner's request), live as build ac2d87c9. |
| 2026-11-15 | Corrected: agents work in Claude Code **and Cowork** (Anthropic's Cowork docs), not plain chat. The guide explains persona vs agent (same power, different knowledge) and the fresh-chat tip. catch-up-project updated. v0.5.4, build 62b7e986. |
| 2026-11-15 | v0.6.0: `catch-up-project` renamed `project-checkpoint` and split by mode (new / catch-up / refresh), with a review of every plan it makes. Design reviewed by the reviewer and devil's-advocate agents first. Quick reference reorganised into a learning order (words → principles → sub-agents → places → planning → prompts). Checks now fingerprint every file in a skill's folder. Build 6717b303. |
| 2026-11-15 | Quick reference: project-checkpoint and its mode lists moved into section 5 (working on a project); section 6 is now individual skills, without per-card checkpoint notes. Build 62f112ff. |
| 2026-11-21 | Quick reference: sub-agents now before the principles; section 5 renamed "How to use"; the top buttons are numbered and named like the section headings. Build 6c16d1c2. |
