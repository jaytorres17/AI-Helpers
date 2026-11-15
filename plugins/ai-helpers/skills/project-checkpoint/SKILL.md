---
name: project-checkpoint
description: Start a new project, pick up one already in progress, or refresh where one stands, from a single trigger (formerly catch-up-project). It works out which of three modes fits (new, catch-up, refresh), runs the ai-helpers personas that mode needs (brief, research, plan, review, challenge, setup check), and keeps a PROJECT_STATUS.md so every session knows where to start. Use when the user says "start a new project", "kick off", "catch up", "where are we", "pick up where we left off", "project checkpoint" or "update the project status", and at the end of each work session on a project. Not for one-off questions or a single document; use write-brief for those.
---

# Project checkpoint

Follow the `working-principles` skill. This is the one trigger for a project's life: it finds
out where the project stands, gets the right personas to establish the goal and the plan, and
leaves a pickup point (`PROJECT_STATUS.md`) so the next session doesn't start from zero.

Each mode lives in its own file in this skill's folder. **Read only the file for the mode you're
in**: `refresh.md`, `new.md` or `catch-up.md`. The status file's layout is in
`status-template.md`.

## Shared rules
- **No writes except the brief and the status file.** Don't change, send, create or close
  anything else, and nothing outward-facing, without the user's OK (principle 6).
- **Effort scales to the stakes.** A quick pass on a low-stakes project is still a pass.
  High stakes means money, security, public or irreversible steps, or commitments to other people.
- **Skills called from here skip their own step 0.** When this skill runs `write-brief` or
  `plan-project`, they skip their "project already under way?" step, so they don't call this
  skill again from inside it.
- **Independence.** Whoever writes the plan doesn't approve it (principle 3). Where agents are
  available (Claude Code and Cowork), run review and challenge steps as separate agents
  (`reviewer`, `devils-advocate`), giving them the brief and the sources, not your conclusions.
  In plain chat, do them in turn, re-check the sources themselves, and say under NOT VERIFIED
  that the check wasn't independent.
- **Few stops.** Bundle what you need to ask into as few messages as
  possible: at most two stops before a plan appears, and one to save.

## Step 0: choose the mode
Check in this order, and stop at the first match:

1. **A `PROJECT_STATUS.md` exists** (or a status section in the project's plan):
   - Marked `Status: draft` → a New run was interrupted. Continue `new.md` from the first step
     not yet done.
   - Missing its *Goal* or *Where it stands* section, the goal is still marked RECONSTRUCTED
     and was never confirmed, or the file can't be read → **Catch-up**, keeping the file as one
     source.
   - Otherwise → **Refresh**. Don't ask the user to confirm this mode; just run it.
2. **Work exists but there's no status file** (files, a repo with real commits, plans, notes,
   issues, earlier chats) → propose **Catch-up**.
3. **Nothing exists, or only scaffolding** (an empty folder or repo, a README stub, template
   files) → propose **New**.

For Catch-up and New, the mode is a proposal. In **one message**, say what you found (the
files and dates you looked at), the mode you propose, and ask:
- whether there's earlier work somewhere you can't see (another chat, folder, repo or Project),
  since that turns New into Catch-up, and
- whether this is really a one-off (a single sitting, no later sessions, no one else
  affected). If it is, say so, offer `write-brief` alone (and `review-work` after the work),
  and don't create a `PROJECT_STATUS.md`.

For New, fold the brief questions into this same message when the request already says what
the outcome is. The user can override the mode either way.

## Finish
End with the report header from the principles (ROLE: project-checkpoint, <mode>). Under
NEEDS YOU, list the open confirmations, the open decisions, and the approval to save the status
file, if it's still pending.
