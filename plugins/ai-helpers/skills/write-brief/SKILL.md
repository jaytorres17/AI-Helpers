---
name: write-brief
description: Turn a request into a clear work brief before starting: outcome, scope and non-goals, what "done" looks like, constraints, stop conditions and who checks it. Use for code changes, project plans, documents, research questions and scheduled tasks, or when the user says "brief", "scope this" or "before we start".
---

# Write a brief

Follow the `working-principles` skill. A brief is the contract the work is checked against,
so a reviewer can tell whether it's done without asking the author.

## Steps
0. **Part of a project?** If there's existing work and no `PROJECT_STATUS.md`, run
   `project-checkpoint` first. It reconstructs the brief from what exists. If the status file
   exists, read it and brief only the *next* piece of work. Skip this step when
   `project-checkpoint` called you.
1. Read what already exists (the repo, the doc, the prior plan, the calendar) before asking
   questions. Don't ask what you can find out yourself.
2. Fill every field below. If something is unknown and the user isn't available, write your
   best assumption and mark it `ASSUMPTION:`. Write `n/a - <reason>` instead of leaving a field blank.
3. Ask the user only about the fields that change what gets done (usually the outcome, scope,
   and anything needing approval). Ask at most three questions at once.
4. Save the brief where the work lives: in the issue, at the top of the plan doc, or as
   `briefs/<date>-<slug>.md` in the project.

## Template

```markdown
# Brief: <short name>

- Tracking:          <issue link, task list item, or plan section>
- Type:              code | plan | document | research | scheduled task | other
- Outcome:           <what exists when this is done, and who uses it>
- In scope:          <bullets>
- Out of scope:      <bullets: things a helpful person might do but shouldn't>
- Done means:        <observable checks, e.g. "tests pass with `npm test`",
                      "plan has an owner and date per milestone",
                      "summary cites a source for every number">
- Constraints:       <deadline, budget, tools, data limits, style>
- Inputs:            <files, links, people, prior decisions>
- Who does it:       <persona or person>
- Who checks it:     <reviewer persona or person; add the devil's advocate if high-stakes>
- Approvals needed:  <send/publish/buy/delete/schedule steps that need the human's yes, or "none">
- Stop and come back if: <ambiguities, conflicts, anything that would lower the bar>
```

## Type-specific additions
- **Code:** the exact test/lint command (the "gate"), the branch, and the files allowed to change.
- **Anything in a GitHub repo:** which automatic checks guard it (see "Repo checks" in
  `plan-project`). If it has none yet, say so and suggest them.
- **Plan:** the planning horizon, who the plan is for, and the decisions it must settle.
- **Document:** the audience, length, tone, and where it will be published.
- **Research:** the exact question, how confident the answer must be, and the deadline.
- **Scheduled task:** the schedule and time zone, where results go, and what a quiet
  (nothing-to-report) run looks like. Continue with `design-scheduled-task`.
