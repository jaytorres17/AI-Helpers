---
name: catch-up-project
description: Pick up a project that's already in progress. It runs every ai-helpers persona in order (inventory, reconstructed brief, status review, devil's advocate, research on open questions, re-plan from today), then writes a PROJECT_STATUS.md so future sessions know where to start. Use when starting work on an existing project, returning after a break, or when the user asks "where are we", "catch up", "status" or "pick up where we left off". If a PROJECT_STATUS.md already exists, run the quick refresh instead of the full catch-up.
---

# Catch up on a project in progress

Follow the `working-principles` skill. The other personas assume a fresh start. This skill
works backwards from what already exists: what's really done, what was meant, and what
comes next. It ends by leaving a **pickup point** (`PROJECT_STATUS.md`) so the next session
doesn't have to do this again.

**This is a read-only pass.** Don't change, send, create or close anything until step 7, and
then only with the user's OK. Tell the user that at the start.

## Choose the mode
- **A `PROJECT_STATUS.md` (or a status section in the plan) exists:** run the **quick refresh**
  at the bottom.
- **Otherwise:** run the **full catch-up** (steps 1–8).

## Full catch-up

### 1. Inventory: what exists (researcher)
Read before asking. Gather everything the project has left behind that you can reach: files
and folders, the repo (README, recent commits, branches, open and closed issues and pull
requests), plans and notes, docs, task lists, calendar items, earlier chats or project
knowledge, scheduled tasks, and the **lessons** for the tools and services the project uses
(the `lessons/` folder and memory, principle 13). Build a fact list where each item is **sourced** (with where you
saw it and its date) or **inferred** (with your reasoning). Note the most recent activity date.

### 2. Reconstruct the brief (write-brief)
From the inventory, write the brief as it *appears* to be: outcome, scope, out of scope, what
"done" means, constraints. Mark each line `FOUND` (written down somewhere, so cite it) or
`RECONSTRUCTED` (your inference).
**Then check with the user before going on:** show the reconstructed brief and ask at most
three questions, only about lines that change what counts as done. Reviewing against the
wrong goal wastes everything after it. If the user isn't available, carry on with the
assumptions clearly marked.

### 3. Status review: where it really stands (reviewer)
Compare the actual state with the brief and with any existing plan. Put every piece of work in
exactly one bucket:

| Bucket | Meaning |
|---|---|
| **Done – verified** | You checked the result itself (ran it, opened it, saw the confirmation) |
| **Done – claimed** | Something says it's done, but you couldn't check it, so list it under NOT VERIFIED |
| **In progress** | Started, not finished: say what's left |
| **Stalled / blocked** | No activity in a while, or waiting on someone or something: say on what |
| **Not started** | In the brief or plan, with no sign of work |
| **Off-plan** | Work that exists but isn't in the brief or plan: keep, drop, or add to scope? |

Raise findings on the blocking / important / minor scale (for example a requirement nobody is
working on, conflicting versions of a document, or a deadline that the remaining work can't meet).

### 4. Challenge the current trajectory (devil's advocate)
Run the `challenge` method on *the project as it's heading now*: if nothing changes, what goes
wrong first? Look at deadlines, assumptions that have aged, risks nobody owns, things that
can't be undone, and people affected who haven't been told. Scale the effort to the stakes,
but always do it: a quick pass on a low-stakes project is still a pass.

### 5. Research open questions (researcher, only if needed)
For factual unknowns that block the next steps (a current price, a deadline, whether a tool
still works that way), run `research` on each one. Skip this step if there are none, and
say that you skipped it.

### 6. Re-plan from today (planner)
Run `plan-project` starting from the **current state, not from zero**. Keep the done work and
plan only what remains. Include:
- **The next three actions**, each with an owner and a "done means" check
- Open decisions for the user, with options
- The top risks from step 4, each with a mitigation
- Off-plan items resolved (kept, dropped or added to scope)

### 7. Write the pickup point
Draft `PROJECT_STATUS.md` (template below) and show it to the user. Once they agree, save it
where the project lives: the repo root, the project folder, or pinned in the project's
knowledge or notes. Offer to create issues or tasks for the next actions too, and only do so
on a yes.

### 7a. Record lessons
Anything this catch-up took real effort to work out (a quirk, a missed step, a costly
mistake) becomes a lesson: project-only lessons go in the status file's *Lessons* section,
and lessons about a tool, service or vendor go in the lessons home (principle 13).

### 7b. Check the setup
Run `check-setup` on the project as it now stands: is the place it lives (chat, Project,
Cowork, scheduled task, Claude Code) still the right one, or should it move or split? Put the
answer and the next check date in the status file's *Setup* section. Offer a move, but don't
make one without the user's OK.

### 8. Keep it current
- Tell the user that from now on, Claude updates `PROJECT_STATUS.md` by itself at the end of
  each work session (principle 1), so they don't need to remember to ask. They can still say
  *"update the project status"* at any time.
- Offer a weekly scheduled quick refresh using `design-scheduled-task`. It's read-only, posts a
  short summary only if something changed, and is scheduled only after they approve it.

### Independence note
Where agents are available (Claude Code and Cowork), run steps 3 and 4 as separate agents
(`reviewer`, then `devils-advocate`). Give each one the reconstructed brief and the inventory's
sources, not your conclusions, so their review is independent. In plain chat, do the steps in
turn, and for steps 3 and 4 re-check the sources themselves rather than relying on your own
summary from step 1. For a high-stakes project, suggest the user run the review in a fresh chat
with only the brief and the sources.

## Quick refresh (when PROJECT_STATUS.md exists)
1. Read `PROJECT_STATUS.md` first. Note its "last updated" date.
2. Look only at what changed since then: new commits, files, issues, messages, calendar items.
3. Move items between buckets with evidence, tick off finished next actions, and add new findings.
3b. If the *Setup* section's next check date has passed, or the `check-setup` signals show up,
   run `check-setup` and update that section.
3c. Add any lessons learned since the last update (principle 13).
4. If the goal itself seems to have changed, or the file is more than about a month old and
   much has happened, recommend a full catch-up instead.
5. Show the updated file, then save it once the user agrees.

## PROJECT_STATUS.md template

```markdown
# Project status: <name>
Last updated: <date> by <person or persona>   ·   Last activity seen: <date>

## Goal (brief)
<one-paragraph outcome + "done means" bullets, or a link to the brief>
<mark anything still RECONSTRUCTED and not yet confirmed by the owner>

## Where it stands
- Done (verified): <item – how it was checked>
- Done (claimed, not verified): <item – what would verify it>
- In progress: <item – what's left – owner>
- Stalled / blocked: <item – waiting on what/whom – since when>
- Not started: <item>

## Next three actions
1. <action> – owner – done means: <check>
2.
3.

## Open decisions
| Decision | Options | Who decides | By when |
|---|---|---|---|

## Top risks
| Risk | Early warning | Mitigation | Owner |
|---|---|---|---|

## Setup
Lives in: <chat | Claude Project | Cowork task | Cowork scheduled task | Claude Code | split: part → place>
Why: <one line>   ·   Last checked: <date>   ·   Next check: <date or trigger>

## Where things live
<links: repo, folders, docs, boards, calendars, scheduled tasks>

## Lessons
<project-only lessons: what happened · how confirmed · rule now; plus links to the
lessons/ files for the tools this project uses>

## Not verified
<what this status rests on but nobody has checked>

## Log
| Date | What changed |
|---|---|
```

End with the report header from the principles (ROLE: catch-up). Under NEEDS YOU, list the
confirmations from step 2, the open decisions, and the approval to save the status file.
