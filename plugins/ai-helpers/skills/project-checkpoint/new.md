# New mode (nothing exists yet)

A new project gets the same forcing as a catch-up, kept light: brief, plan, an independent
check, and a pickup point. Keep to at most two stops before the plan appears.

## 1. Brief (write-brief)
Run `write-brief` (skip its step 0). Ask at most three questions, folded into the step 0
message where possible. **The user's confirmation is the check on the brief**; don't send it
to a reviewer.

Once confirmed, save the brief where the work will live, and save a draft `PROJECT_STATUS.md`
right away (`status-template.md`, with `Status: draft` and the goal filled in). Tell the user in
one line. If the session ends here, the next trigger continues from step 2.

## 2. Research (researcher, only if needed)
For factual unknowns that block the plan (a price, a deadline, whether a tool can do it), run
`research` on each. Skip this step if there are none, and say so.

## 3. Plan (planner)
Run `plan-project` (skip its step 0) from the confirmed brief. Include the next three actions,
each with an owner and a "done means" check.

## 4. Check the plan (reviewer, devil's advocate)
- **Low stakes:** one pass. Review the plan against the brief (`review-work`), then add a short
  challenge section: what breaks first?
- **High stakes** (as defined in SKILL.md): two separate steps. `review-work` first, then
  `challenge`. In Claude Code and Cowork, run each as a separate agent.
- If the review or challenge changes the plan, re-review **only what changed**, once. Anything
  still open after that goes under NEEDS YOU.

## 5. Setup (check-setup)
Run `check-setup` and give its answer in one line: stay, move or split, and why. Put it, with a
next check date, in the *Setup* section.

## 6. Save the pickup point
Fill in the rest of the status file, remove `Status: draft`, and add a *Log* row recording the
plan's review verdict. Show it to the user and save it once they agree.

Then make **one** closing offer with everything optional in it: create issues or tasks for the
next actions, move the work if check-setup suggested it, or schedule a weekly refresh with
`design-scheduled-task`. Do only what they say yes to.

From now on the project is in Refresh mode: tell the user that Claude updates the status file
by itself at the end of each work session (principle 1).
