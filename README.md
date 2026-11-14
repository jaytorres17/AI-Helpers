# AI-Helpers

My personal toolkit for working with AI coding agents (Claude Code, GitHub Copilot, Codex).
It holds a pinned copy of two open-source projects whose methodology I follow, plus notes on
how to bring that methodology into any new project.

## What's in here

| Path | What it is |
|---|---|
| `upstream/department-of-internal-arguments/` | **DoIA**: ready-made AI agent roles (implementer, reviewer, adversarial-reviewer, researcher, transcriber, cloud-engineer, devops-engineer), 18 topic "packs", policies, and the brief/lead templates. **This is the part I use in every project.** |
| `upstream/scrum-around-and-find-out/` | **SAFO**: a GitHub Project board defined as code, plus agent routing and a playbook of lessons. Useful once I run several projects with several agents; optional for now. |
| `UPSTREAM.md` | Which exact commit of each project is copied here, and the license terms. |
| `scripts/update-upstream.sh` | Refreshes the copies to a newer commit. |

Both projects are by ChiefGyk3D and are licensed under Apache-2.0. Their `LICENSE` and `NOTICE`
files are kept inside each folder, which is what the license asks for.

## The methodology in one minute

- **Roles, not a pile of prompts.** Each kind of work goes to a role with fixed rules: the
  *implementer* writes code and runs the tests, the *reviewer* checks it independently, and the
  *adversarial-reviewer* tries to break anything security-sensitive.
- **Packs are knowledge you load only when needed.** For example `aws`, `linux-platform`,
  `threat-model` or `web-quality`. Name them in the brief for the task.
- **Every task starts with a brief** (`templates/brief.md`): the goal, what's in and out of
  scope, the test command ("gate"), and which role and model to use.
- **The lead** (`templates/lead.md`) is the main session, which means you plus your top-level
  Claude chat. It hands out work, reads the reports, and is the only one that pushes or merges.
- **One report format.** Every agent's report starts with the same header, so you can tell at a
  glance what ran, what passed, and what wasn't verified.

Read more: `upstream/department-of-internal-arguments/docs/what-and-why.md` and
`upstream/scrum-around-and-find-out/docs/why.md`.

## Using it in a new project

### Option A: install once on your own computer (every project gets it)

This puts the roles into your personal Claude Code folder (`~/.claude`), so they're available in
**every** project you open, and the project repos stay unchanged.

```sh
git clone https://github.com/jaytorres17/AI-Helpers.git ~/AI-Helpers
cd ~/AI-Helpers/upstream/department-of-internal-arguments

# 1. Preview. This writes nothing; read what it lists.
python3 scripts/install.py --target ~/.claude --layout user --adapter claude

# 2. Install for real.
python3 scripts/install.py --target ~/.claude --layout user --adapter claude --apply
```

You need Python 3.11 or newer and nothing else. Start a new Claude Code session and type
`/agents` to see the roles.

### Option B: install into one project (the files travel with that repo)

Use this when you want the roles committed into a specific project, for example so that cloud
sessions or teammates get them too.

```sh
cd ~/AI-Helpers/upstream/department-of-internal-arguments

# Preview, then apply. --pack limits which packs get installed (repeat it for several).
python3 scripts/install.py --target /path/to/my-project --adapter claude --pack web-quality
python3 scripts/install.py --target /path/to/my-project --adapter claude --pack web-quality --apply

# Optional: add "the lead" rules to that project's CLAUDE.md
python3 scripts/install.py --target /path/to/my-project --adapter none --lead CLAUDE.md --apply
```

This writes `.claude/agents/*.md` and `.claude/skills/pack-*/SKILL.md` into the project. Commit
them like any other file. Use `--adapter copilot`, `both` or `codex` for other tools.

### Option C: in a Claude Code cloud session

In a cloud session, ask Claude to add the `jaytorres17/AI-Helpers` repo, then ask it to copy the
roles you want from `upstream/department-of-internal-arguments/.claude/` into the project you're
working on. Those are the same generated files the installer writes.

## Tips for getting started

- **Start small.** Begin with just `implementer` and `reviewer`, plus one pack that matches the
  project. Add more once you see what helps, because changing many things at once makes it hard
  to tell what worked.
- **The lead rules are strict on purpose.** They assume every task has a GitHub issue and that a
  reviewer checks every change. That's a good habit, but if it feels heavy for a small personal
  project, start without `--lead` and add it later.
- **Model names are pinned in the agent files.** Each role names a specific Claude model.
  Change the `model:` line in a project's copy if you want something cheaper or stronger.

## Keeping up to date

```sh
scripts/update-upstream.sh            # moves both copies to the latest commit on main
scripts/update-upstream.sh <repo> <commit>   # or pin one repo to a specific commit
git diff --stat                        # review what changed, then commit
```

Then re-run the installer with `--update` in any project (or `~/.claude`) that you installed into.
