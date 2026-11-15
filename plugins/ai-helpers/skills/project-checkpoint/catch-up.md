# Catch-up mode (work exists, no status file)

Work backwards from what already exists: what's really done, what was meant, and what comes
next. **This is a read-only pass.** Don't change, send, create or close anything until step 7,
and then only with the user's OK. Tell the user that at the start.

## 1. Inventory: what exists (researcher)
Read before asking. Gather everything the project has left behind that you can reach: files
and folders, the repo (README, recent commits, branches, open and closed issues and pull
requests), plans and notes, docs, task lists, calendar items, earlier chats or project
knowledge, scheduled tasks, and the **lessons** for the tools and services the project uses
(the `lessons/` folder and memory, principle 13). Build a fact list where each item is **sourced** (with where you
saw it and its date) or **inferred** (with your reasoning). Note the most recent activity date.

## 2. Reconstruct the brief (write-brief)
From the inventory, write the brief as it *appears* to be: outcome, scope, out of scope, what
"done" means, constraints. Mark each line `FOUND` (written down somewhere, so cite it) or
`RECONSTRUCTED` (your inference).
**Then check with the user before going on:** show the reconstructed brief and ask at most
three questions, only about lines that change what counts as done. Reviewing against the
wrong goal wastes everything after it. If the user isn't available, carry on with the
assumptions clearly marked.

## 3. Status review: where it really stands (reviewer)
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

## 4. Challenge the current trajectory (devil's advocate)
Run the `challenge` method on *the project as it's heading now*: if nothing changes, what goes
wrong first? Look at deadlines, assumptions that have aged, risks nobody owns, things that
can't be undone, and people affected who haven't been told. Scale the effort to the stakes,
but always do it: a quick pass on a low-stakes project is still a pass.

## 5. Research open questions (researcher, only if needed)
For factual unknowns that block the next steps (a current price, a deadline, whether a tool
still works that way), run `research` on each one. Skip this step if there are none, and
say that you skipped it.

## 6. Re-plan from today (planner)
Run `plan-project` starting from the **current state, not from zero**. Keep the done work and
plan only what remains. Include:
- **The next three actions**, each with an owner and a "done means" check
- Open decisions for the user, with options
- The top risks from step 4, each with a mitigation
- Off-plan items resolved (kept, dropped or added to scope)

## 6a. Review the re-plan (reviewer)
The planner doesn't approve its own plan (principle 3). Run `review-work` on the re-plan
against the brief from step 2. Give the reviewer the brief, the sources and the plan, not your
step 3 conclusions. If it changes the plan, re-review only what changed, once; anything still
open goes under NEEDS YOU. Record the verdict in the status file's *Log*.

## 7. Write the pickup point
Draft `PROJECT_STATUS.md` (`status-template.md`) and show it to the user. Once they agree, save it
where the project lives: the repo root, the project folder, or pinned in the project's
knowledge or notes.

## 7a. Record lessons
Anything this catch-up took real effort to work out (a quirk, a missed step, a costly
mistake) becomes a lesson: project-only lessons go in the status file's *Lessons* section,
and lessons about a tool, service or vendor go in the lessons home (principle 13).

## 7b. Check the setup
Run `check-setup` on the project as it now stands: is the place it lives (chat, Project,
Cowork, scheduled task, Claude Code) still the right one, or should it move or split? Put the
answer and the next check date in the status file's *Setup* section.

## 8. Keep it current
- Tell the user that from now on, Claude updates `PROJECT_STATUS.md` by itself at the end of
  each work session (principle 1), so they don't need to remember to ask. They can still say
  *"update the project status"* at any time.
- Make **one** closing offer with everything optional in it: create issues or tasks for the
  next actions, move the work if step 7b suggested it, or schedule a weekly refresh with
  `design-scheduled-task` (read-only, posts only if something changed). Do only what they say
  yes to.

## Independence
Where agents are available (Claude Code and Cowork), run steps 3, 4 and 6a as separate agents
(`reviewer`, then `devils-advocate`, then `reviewer` again). Give each one the reconstructed
brief and the inventory's sources, not your conclusions, so the check is independent. In plain
chat, do the steps in turn, re-check the sources themselves rather than relying on your summary
from step 1, and say under NOT VERIFIED that the checks weren't independent. For a high-stakes
project, suggest the user run the review in a fresh chat with only the brief and the sources.
