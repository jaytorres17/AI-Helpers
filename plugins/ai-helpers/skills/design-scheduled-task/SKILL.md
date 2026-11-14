---
name: design-scheduled-task
description: Design a recurring or scheduled task (a Cowork scheduled task, a Claude Code scheduled task or loop, a cron job, or a weekly check-in) so it runs safely unattended. It covers a standalone prompt, a fixed schedule and time zone, read-only by default, pre-approved side effects only, a quiet-run rule and a failure rule. Use whenever the user wants something to happen "every day", "weekly", "remind me", "keep an eye on" or "check on".
---

# Design a scheduled task

Follow the `working-principles` skill. A scheduled task runs when nobody is watching, so every
rule has to be written *into the task itself*. It can't ask follow-up questions, and it won't
remember this conversation.

## Steps
1. **Brief it** with `write-brief` (type: scheduled task): the outcome, who reads the
   result, and what "done" means for one run.
2. **Pick the schedule:** how often, the time and **time zone**, and when it should end (a date,
   or "until the project closes"). Avoid exactly :00 or :30; a few minutes off is less likely to be delayed.
3. **Decide what it may do on its own.** By default it is **read-only**: it reads, summarizes and
   reports. Any side effect (send, post, create, edit, delete, buy) must be listed in the
   task *by the human, by name and scope*, e.g. "may post one message to #team-status". Paid
   actions are never pre-approved. The task asks instead.
4. **Write a standalone prompt.** Assume zero memory: include the goal, the sources to read, the
   exact output format, where the output goes, and the rules below. Name files, channels and
   calendars exactly.
5. **Define a quiet run:** what it does when there's nothing new, e.g. "send nothing" or
   "post one line: no change". Unattended tasks shouldn't create noise.
6. **Define failure:** if a source is unreachable or the result looks wrong, report the problem
   with the error. Don't retry endlessly, guess, or quietly skip the run.
7. **Make it idempotent:** running twice shouldn't double-post or double-create. Check for
   existing output first.
8. **Set a review date** for the task itself (e.g. after 2 weeks): is it still useful, too noisy,
   or missing things? Record it in the plan.
9. **Get the human's OK** on the final prompt, schedule and allowed side effects before creating
   it (principle 6). Creating the schedule is itself an action that needs approval.

## Prompt template

```markdown
# <Task name>: runs <schedule> (<time zone>)

Goal: <one sentence: what this run produces and for whom>
Read: <exact sources: files, folders, repos, inboxes, calendars, URLs>
Produce: <exact format, e.g. the report header + 5 bullets max>
Deliver to: <exact destination>

Allowed without asking: <read-only actions> <plus any named side effects the human approved>
Never: send to anyone else, delete, buy, change settings, or act outside the sources above.
If nothing changed: <quiet-run behavior>
If something fails: report what failed and the error message; do not retry more than once.
Before posting: check whether this run's output already exists; if so, don't post again.
```

## Review checklist (for `review-work`)
- The prompt works with no prior conversation, and all names and links are exact.
- The schedule and time zone are explicit, and there's an end or review date.
- Side effects are none, or each one is named and approved by the human.
- Quiet-run, failure and duplicate rules are present.
- The output destination is allowed for this material (principle 10).

End with the report header from the principles (ROLE: scheduler).
