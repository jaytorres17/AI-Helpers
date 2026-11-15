---
name: guide
description: Quick help on using the ai-helpers plugin itself, always answered from the skills as they are installed right now. It lists what's available, says what to type for a situation, and checks the installed version against the quick-reference page. Use when the user asks "how do I use ai-helpers", "what skills do I have", "what should I say to…", "which helper for this?", "what version is installed" or "is my quick reference up to date".
---

# ai-helpers guide

Answer from **what is installed now**, not from memory or an old page. The skills listed in
your current session are the source of truth. The quick-reference page is a snapshot and can
fall behind.

## When asked what's available
1. List every skill from the ai-helpers plugin that's in your current session, each with one
   line in plain words and one example of what to type. If you can see the plugin's version
   (in `plugin.json`, the plugin page, or `claude plugin list`), say it. If you can't, say so.
2. Group them by situation:
   - **Starting, picking up or refreshing a project:** project-checkpoint (it picks new,
     catch-up or refresh mode itself)
   - **A one-off task, not a project:** write-brief, then review-work after
   - **Planning on its own:** plan-project
   - **Checking work:** review-work, then challenge for anything high-stakes
   - **Finding things out:** research
   - **Recurring work:** design-scheduled-task
   - **Is this in the right place?:** check-setup
   - **The rules behind all of them:** working-principles
   - **This help:** guide
   Include any skill that's installed but not in these groups, and leave out any listed here
   that isn't installed.

## When asked "what should I do / say for X"
Pick the one or two skills that fit, give the exact sentence to type, and say what will
happen (including where it will stop to ask them). Keep it short.

## Is the quick reference up to date?
The quick-reference page shows a version stamp ("Describes ai-helpers vX.Y.Z"). If the user
gives you that version, compare it with the installed version and skill list:
- **Same version, same skills:** it's current.
- **Different:** say which skills are new, renamed or missing on the page, and suggest
  updating the page. The source lives in the AI-Helpers repo at `docs/quick-reference.html`.

The page's footer also shows a **build ID** ("Build xxxxxxxx"), which identifies that exact
version of the page. If you can read the repo (Claude Code, or a session with the repo), run
`python3 scripts/check-quick-reference.py` or read the build ID in `docs/quick-reference.html`'s
footer and compare it with the one the user sees. Same ID means the published page is current;
a different one means it needs republishing. If you can't reach the repo, say so and tell the
user where to look instead of guessing.

## Output
Plain, short answers. Don't use the full report header unless the user asks for it.
