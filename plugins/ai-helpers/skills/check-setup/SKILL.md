---
name: check-setup
description: Decide where a piece of work should live (a regular chat, a Claude Project, a Cowork task, a Cowork scheduled task, or Claude Code) and whether the current setup is still the efficient one. Recommends stay, move or split, and hands the work over cleanly if the user agrees. Use when a chat is growing beyond a quick question, when the kind of work changes (talking to doing, or doing to building code), during project checkpoints and status refreshes, on a recurring setup review, or when the user asks "should this be a project?" or "is this the right place for this?"
---

# Check the setup: is this the right place for this work?

Follow the `working-principles` skill. Work often starts in whatever was open (usually a quick
chat) and grows. This skill checks whether the current place still fits, and if it doesn't,
recommends where the work should go and moves it cleanly. **It recommends only. Nothing moves
without the user's OK.**

## The places, and what each is for

| Place | Best for | Signs it's the wrong place |
|---|---|---|
| **Regular chat** | One-off questions, quick drafts, brainstorming, anything finished in one sitting | You keep coming back to it, re-explaining context, or re-uploading the same files |
| **Claude Project** | Ongoing *thinking and writing* work on one topic: shared instructions and reference files across many chats, planning, docs, research | It's mostly *doing* (moving files, working across apps, producing many deliverables), or it's code that needs to run |
| **Cowork task** | Multi-step *doing* work: working with files and folders, using connected apps, producing documents or spreadsheets, longer tasks that can run while you're away | It's a quick question (use chat), or it's software that needs a repo, tests and versions (use Claude Code) |
| **Cowork scheduled task** | The same request on a rhythm: daily digests, weekly check-ins, "keep an eye on X" | It needs judgment calls each time, it's usually quiet or ignored, or it needs approvals every run |
| **Claude Code** (desktop, terminal or cloud) | Building software: code that needs to run, be tested, version-controlled and reviewed in a repo; automating with scripts | The output is a plan, document or decision rather than working code |

Often the best answer is a **split**, with each part in the place it fits. For example: plan in a
Project, build in Claude Code, and run the weekly status check as a Cowork scheduled task.
Moving *down* is valid too: a Project with one chat, or a repo for something that was really
just a document, is overhead you can drop.

## Signals to watch for

Check these at the start of substantial work and at natural checkpoints (when a deliverable is
finished, when the topic changes, or when the conversation has become long):

- **Repeat visits:** this is the second or third session on the same thing.
- **Re-explaining:** context, preferences or files are being restated or re-uploaded.
- **Long conversation:** early details are being lost, contradicted or asked for again.
- **Talking turned into doing:** the work is now editing files, using several apps, or making
  many deliverables.
- **Doing turned into building:** the code is more than a snippet, needs to run, or needs
  saving and versioning.
- **A rhythm appeared:** the user has asked for the same thing on a schedule two or more times,
  or says "every", "remind me" or "keep checking".
- **Several threads:** the work has split into parallel pieces that need tracking.
- **Overkill:** the setup costs more attention than the work (an empty Project, a scheduled
  task that's always quiet, a repo nobody runs).

**In a chat, flag it briefly.** When two or more signals show up, add one line at the end of the
reply, e.g. *"This has grown into an ongoing project. Want me to check whether it should move
to a Claude Project?"* Raise it at most once per session unless things change; don't nag.

## Steps
1. **Describe the work as it is now:** what kind (thinking/writing, doing, building, recurring),
   how often it's touched, what it needs (files, apps, code, a schedule), and who else is involved.
2. **Score the current place** against the table and signals: fits, outgrowing it, or overkill.
3. **Recommend one of:**
   - **Stay:** it fits. Say when to check again.
   - **Move to <place>:** say what gets better, what it costs to move, and what's lost if you don't.
   - **Split:** say which part goes where, and how they stay connected (usually a shared
     `PROJECT_STATUS.md` or brief).
4. **Check availability.** Some places depend on the user's plan or device (for example
   Cowork or scheduled tasks). If you're unsure whether they have it, ask; don't assume.
5. **If the user agrees, hand it over** (below). Never create Projects, tasks or schedules
   without that OK.
6. **Record the decision** in `PROJECT_STATUS.md` under *Setup* with the next check date.

## Handing work over to the new place
1. **Write the handoff.** If a `PROJECT_STATUS.md` exists, update it. If not, write one with
   `project-checkpoint` (it's built for exactly this). It must include the goal, decisions made
   so far and why, the current state, the next three actions, open questions, and where all
   files and links are.
2. **List what to bring:** files, instructions or preferences to add to the new place, and
   connectors it needs.
3. **Tell the user exactly how** to start in the new place: what to create, what to paste or
   upload, and the first message to send there (e.g. *"Read PROJECT_STATUS.md and run a quick
   refresh"*).
4. **Leave a pointer** in the old place: one line saying where the work moved and when, so
   nobody continues the old thread by accident.
5. **First session in the new place:** start with `project-checkpoint` (Refresh mode)
   to confirm nothing was lost in the move.

## Recurring setup review
- Every `project-checkpoint` run, in every mode, includes this check (the *Setup* section of
  `PROJECT_STATUS.md`).
- **Optional monthly review:** offer a scheduled task (designed with `design-scheduled-task`)
  that reads the `PROJECT_STATUS.md` files in one agreed folder or repo, checks each project's
  setup against the signals, and sends one short list: *stay / consider moving / consider
  retiring*. It's read-only and moves nothing. A scheduled task can only see what it's given
  access to, so it can't review loose chats. That's why the in-chat flag above matters.

## Output
The report header from the principles (ROLE: setup check), then:

```
CURRENT PLACE:   <where it lives now>
WORK IS NOW:     <kind · how often · what it needs>
SIGNALS:         <which fired, with evidence>
RECOMMENDATION:  stay | move to <place> | split: <part → place, ...>
WHY:             <what gets better; cost of moving; cost of not moving>
TO MOVE:         <handoff steps, or "n/a">
NEXT CHECK:      <date or trigger>
```
