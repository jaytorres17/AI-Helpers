# AI-Helpers

My personal toolkit for working with AI on **any** kind of project: building code, planning
projects, writing, research, and Cowork or scheduled tasks. It has two parts:

1. **The `ai-helpers` plugin** (`plugins/ai-helpers/`): my own general-purpose personas and
   working principles, adapted from the projects below. **This is what I install everywhere.**
2. **Links to two open-source projects** whose methodology the plugin is based on
   ([DoIA](https://github.com/ChiefGyk3D/department-of-internal-arguments) and [SAFO](https://github.com/ChiefGyk3D/scrum-around-and-find-out)), with the commit each was last reviewed at, in `UPSTREAM.md`.

## What's in here

| Path | What it is |
|---|---|
| `plugins/ai-helpers/` | The plugin: 10 skills and 4 agents (below). Works in Claude Code and Cowork. |
| `.claude-plugin/marketplace.json` | Makes this repo installable as a plugin marketplace. |
| `docs/quick-reference.html` | The **[AI-Helpers Field Guide](https://claude.ai/artifact/5cS4biHpUhK4P9AE1vcWCQ)**: copy-and-paste prompts for every skill. This file is the master copy; the link is the published view. A check on every pull request flags it when it falls behind the plugin. |
| `PROJECT_STATUS.md` | Where this project stands: goal, status, next actions, decisions, risks. Claude updates it at the end of each work session. |
| `lessons/` | The lessons home: one file per tool or topic, for things that took real effort to figure out. Project-only lessons go in that project's `PROJECT_STATUS.md`. |
| `templates/global-instructions.md` | A short paste-in version of the principles for places that can't install plugins (claude.ai preferences, ChatGPT, Copilot, `~/.claude/CLAUDE.md`). |
| `UPSTREAM.md` · `scripts/upstream.py` | Links to the two upstream projects, the commit each was last reviewed at, their licenses, and the script that checks for anything new. |

## The personas

**Skills, personas and agents.** A *skill* is a packaged set of instructions Claude loads when
it's needed; every item below is one, and skills work on every Claude surface. Some skills are
*personas*: roles with their own point of view and limits (planner, reviewer, devil's advocate,
researcher, scheduler). The others are procedures (`write-brief`, `project-checkpoint`,
`check-setup`), the rules (`working-principles`) or help (`guide`). An *agent* is a persona run as a separate helper with its own memory and tools, so its
check is independent; it works in Claude Code and Cowork, not plain chat. Four personas have one.
A persona isn't weaker than an agent (it's the same Claude); it just knows your whole
conversation, which helps for everyday work and can soften a check of work it helped make.
For an independent check in plain chat, start a fresh chat with only the brief and the work.

| Skill | Persona | Use it for | Code | Planning | Docs / research | Scheduled tasks |
|---|---|---|:-:|:-:|:-:|:-:|
| `guide` | – | Help on ai-helpers itself: what's installed now, what to type, and whether the quick reference is current | ✓ | ✓ | ✓ | ✓ |
| `working-principles` | (shared rules) | Loaded by every persona: the principles and the report header | ✓ | ✓ | ✓ | ✓ |
| `project-checkpoint` | (runs them all) | **One trigger for a project's life**, in three modes: *new* (brief → plan → independent check → `PROJECT_STATUS.md`), *catch-up* (inventory → reconstructed goal → status review → devil's advocate → research → re-plan → review of the re-plan → `PROJECT_STATUS.md`) and *refresh* (read and update the status file). Formerly `catch-up-project` | ✓ | ✓ | ✓ | ✓ |
| `check-setup` | – | **Is this in the right place?** Chat vs Claude Project vs Cowork task vs scheduled task vs Claude Code; recommends stay / move / split and hands over cleanly | ✓ | ✓ | ✓ | ✓ |
| `write-brief` | – | Scoping any task before starting | ✓ | ✓ | ✓ | ✓ |
| `plan-project` | **planner** | Milestones, owners, dates, risks, decisions, review cadence | ✓ | ✓ | ✓ | ✓ |
| `review-work` | **reviewer** | Independent check against the brief: two verdicts plus findings | ✓ | ✓ | ✓ | ✓ |
| `challenge` | **devil's advocate** | Breaking high-stakes work before it ships | ✓ | ✓ | ✓ | ✓ |
| `research` | **researcher** | Sourced answers with confidence levels; you decide | ✓ | ✓ | ✓ | |
| `design-scheduled-task` | **scheduler** | Safe unattended tasks: standalone prompt, read-only by default, quiet and failure rules | | ✓ | | ✓ |

In Claude Code and Cowork the four bold personas are also **agents** (subagents) that load their skill, so
you can say *"have the reviewer agent check this plan"* and it runs in its own context. For
writing code, the main session (or DoIA's [`implementer`](https://github.com/ChiefGyk3D/department-of-internal-arguments/blob/main/roles/implementer.md)
role) does the work and the ai-helpers reviewer checks it.

### The principles in one breath
Check where things stand → brief first → separate doing from checking → done means verified →
look before instructing → never infer approval → act, then report → never lower the bar → no
hidden work → material only goes where it's allowed → ask for access once → let tools count →
write lessons where they'll be found → keep work in the right place → change one thing at a
time → one report shape. The full text is in
`plugins/ai-helpers/skills/working-principles/SKILL.md`.

### Starting or picking up a project
Say *"project checkpoint"*, *"start a new project"* or *"catch up on this project"*.
`project-checkpoint` looks at what exists, tells you which mode it proposes and what it found,
and asks whether there's earlier work somewhere it can't see (or whether this is really a
one-off, in which case it just writes a brief).

- **New** (nothing exists yet): brief, confirmed by you → research if something blocks the
  plan → planner → the plan is reviewed (and challenged; as separate agents when the stakes
  are high) → setup check → `PROJECT_STATUS.md`. A draft status file is saved as soon as you
  confirm the brief, so an interrupted start picks up where it stopped.
- **Catch-up** (work exists, no status file): every persona in order:
  1. **Inventory:** reads everything the project has left behind (files, repo, issues, docs, chats).
  2. **Reconstructs the goal** and **checks it with you** (at most 3 questions) before going on.
  3. **Reviewer:** sorts the work into *done – verified*, *done – claimed*, *in progress*,
     *stalled*, *not started* and *off-plan*.
  4. **Devil's advocate:** what goes wrong first if nothing changes?
  5. **Researcher:** only for factual unknowns blocking the next steps.
  6. **Planner:** re-plans from today, keeping what's done, and lists the next three actions,
     and a **reviewer** checks that re-plan.
  7. Writes **`PROJECT_STATUS.md`** (after you OK it). That's the pickup point.
- **Refresh** (a status file exists): the common case. At the start of a session it reads the
  file and summarises what changed; at the end it updates the file by itself, with no agents
  and no questions.

Each mode is its own file in the skill's folder, so Claude reads only the one it needs. You can
also say *"update the project status"* any time, or schedule a weekly refresh. It's read-only
and only posts when something changed.

### Is this in the right place?
Work often starts in a quick chat and grows. `check-setup` compares the work against each
place (**chat** for one-offs, a **Claude Project** for ongoing thinking and writing, a
**Cowork task** for multi-step doing with files and apps, a **Cowork scheduled task** for
rhythms, **Claude Code** for software) and recommends *stay*, *move* or *split*. If you agree,
it writes a handoff (`PROJECT_STATUS.md`) and tells you exactly how to start in the new place.

It comes back around three ways:
- **In chat:** when signs pile up (repeat visits, re-explaining, a long thread, talk turning
  into doing or code, a rhythm appearing), Claude flags it in one line, at most once per session.
- **On every project checkpoint:** `PROJECT_STATUS.md` has a *Setup* section with
  a next-check date.
- **Monthly (optional):** a read-only scheduled task reviews the status files in one folder or
  repo and lists *stay / consider moving / consider retiring*.

### A typical flow
1. *"Project checkpoint"* → `project-checkpoint` sets up the brief, plan, check and status file.
2. Do the work, whether that's code, a doc or bookings.
3. *"Review it against the brief"* → reviewer
4. At the end of the session the status file updates itself; next time, start with
   *"project checkpoint"* again.

For a one-off task, skip the project: *"Write a brief for …"* → do it → *"review it against the
brief"*. The skills also work one at a time (*"plan it"*, *"challenge it"*, *"set up a weekly
check-in on this"*).

## Installing it

### Claude Code (on your computer): once, for every project
In any Claude Code session:
```
/plugin marketplace add jaytorres17/AI-Helpers
/plugin install ai-helpers@ai-helpers
```
Because this repo is **private**, your computer needs GitHub access (`gh auth login`, or Git
already signed in). Update later with `/plugin marketplace update ai-helpers`. To check it's
working, type `/agents` and look for planner, reviewer, devils-advocate and researcher.

### Cowork (Claude desktop app)
Cowork uses the same plugin format. Add this repo as a plugin marketplace from Cowork's
plugin settings, then install `ai-helpers`. Cowork will need access to your GitHub because
the repo is private. Skills are the part that matters there: ask *"use the plan-project
skill"* or *"design a scheduled task for …"*. The scheduled-task skill writes the prompt for
you to approve before anything gets scheduled.

### Claude Code cloud sessions (like claude.ai/code)
Ask Claude to add the `jaytorres17/AI-Helpers` repo to the session and use the skills from
`plugins/ai-helpers/skills/`. Or commit the plugin to a project's `.claude/` folder (copy the
`skills/` and `agents/` folders into the project's `.claude/`) so every session in that repo has it.

### Everywhere else
Paste `templates/global-instructions.md` into the tool's custom instructions.

## The upstream projects

Both are by ChiefGyk3D under Apache-2.0. This repo links to them rather than keeping copies;
the plugin's `NOTICE` says what was adapted, and `UPSTREAM.md` records the commit last reviewed.

- **[DoIA](https://github.com/ChiefGyk3D/department-of-internal-arguments)**, for deeper code work: clone it on your own computer, read the script, then
  install its code roles and packs into a project.
  ```sh
  git clone https://github.com/ChiefGyk3D/department-of-internal-arguments.git
  cd department-of-internal-arguments
  python3 scripts/install.py --target /path/to/project --adapter claude --pack web-quality          # preview
  python3 scripts/install.py --target /path/to/project --adapter claude --pack web-quality --apply  # install
  ```
  `--target ~/.claude --layout user` installs it for all projects instead. You need Python 3.11+.
  Start small: `implementer` and `reviewer` and one pack.
- **[SAFO](https://github.com/ChiefGyk3D/scrum-around-and-find-out)**: come back to it once several projects need one shared board and agent routing.

Read more: [DoIA: what and why](https://github.com/ChiefGyk3D/department-of-internal-arguments/blob/main/docs/what-and-why.md) and
[SAFO: why](https://github.com/ChiefGyk3D/scrum-around-and-find-out/blob/main/docs/why.md).

## Checks on every pull request

The `Checks` workflow runs automatically on GitHub:

| Check | Fails when |
|---|---|
| `quick-reference` | A skill was added, renamed or **changed** since the quick reference was last reviewed, its version stamp is wrong, or the page was edited without updating its build ID. The build ID in the page's footer tells you whether the published page matches the repo |
| `repo` | Plugin files changed without the version going up; a skill or agent is malformed or refers to a missing skill; a link points to a missing file |
| `secrets` | A key, token or password shows up (gitleaks). It scans each pull request's commits, plus the **whole history** every Monday and whenever you press **Run workflow** on the Actions tab. The check's summary page shows **how many commits were in range**, and the check fails if that's 0 |
| `pins` (Upstream) | A commit recorded in `UPSTREAM.md` doesn't exist upstream. Runs on pull requests that change it, and monthly |

Run the first two yourself with `python3 scripts/check-quick-reference.py` and
`python3 scripts/check-repo.py`. **These checks are advisory here:** GitHub Free can't require
checks on a private repo (no rulesets or branch protection without a paid plan or a public
repo), so a pull request can still be merged while red. The rule is a habit instead: **never
merge on red.** If the repo becomes public or moves to a paid plan, add a rule for `main` under
**Settings → Rules** requiring `quick-reference`, `repo` and `secrets` (`pins` only runs when
`UPSTREAM.md` changes, so leave it optional).

## Keeping things up to date

- **Upstream projects:** on the 1st of each month, the **Upstream** workflow checks whether DoIA
  or SAFO has new commits since the one we last reviewed. If so, the run fails (so GitHub
  notifies you) and its summary lists the new commits with a compare link. Then ask Claude to
  *"review the upstream changes"*: it reads what changed, tells you whether anything is worth
  adopting into the plugin, and records the new reviewed commit in `UPSTREAM.md`. Recording a
  review never changes the plugin by itself. Run the check any time from **Actions → Upstream →
  Run workflow**, or locally with `python3 scripts/upstream.py status`.
- **The plugin:** edit the skills, bump `version` in `plugins/ai-helpers/.claude-plugin/plugin.json`,
  and check with `claude plugin validate plugins/ai-helpers`.
