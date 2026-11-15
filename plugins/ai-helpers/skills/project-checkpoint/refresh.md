# Refresh mode (a PROJECT_STATUS.md exists)

The common case: the start or end of a session on a project that already has a status file.
It uses no agents and doesn't ask which mode to run.

## At the start of a session
1. Read `PROJECT_STATUS.md`. Note its *Last updated* and *Last activity seen* dates.
2. Look only at what changed since *Last activity seen*: new commits, files, issues, messages,
   calendar items.
3. Re-check anything listed as *Done (claimed, not verified)* that you can now check.
4. Give the user a short summary (five lines at most): where it stands, what changed, and the
   next three actions. **Don't save anything yet** unless they ask.

## At the end of a session (principle 1)
1. Move items between buckets with evidence, tick off finished next actions, and add new
   findings. Each *Done (verified)* line says how it was checked and when.
2. If the *Setup* section's next check date has passed, or the `check-setup` signals show up,
   run `check-setup` and update that section.
3. Add any lessons learned since the last update (principle 13).
4. Update *Last updated* and *Last activity seen*, add a *Log* row, and **save without asking**:
   updating the record is part of the work. Say so in one line ("Updated PROJECT_STATUS.md: …").
   If you can't write the file here, give the user the updated text to paste.

## When to switch to Catch-up
Recommend a full catch-up (`catch-up.md`) instead, and say why, if:
- the goal itself seems to have changed, or
- the file is more than about a month old and much has happened since, or
- what you see contradicts the file in ways a refresh can't settle (work marked done is
  missing, or there's a lot of work it doesn't mention).
