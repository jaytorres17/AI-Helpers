# Claude plugins

### Inspect a plugin folder without installing it (2026-11-14)
- **What happened:** `claude plugin details ./path` failed with "not found", and
  `claude plugin details --plugin-dir ./path` failed with "unknown option".
- **How confirmed:** verified: run in Claude Code 2.1.325 on 2026-11-14.
- **Rule now:** put `--plugin-dir` before the subcommand:
  `claude --plugin-dir ./plugins/ai-helpers plugin details ai-helpers`.

### Installs come from the default branch (2026-11-14)
- **What happened:** new skills were pushed to a branch but weren't available to install yet.
- **How confirmed:** inferred: a marketplace added as `owner/repo` reads the repo's default
  branch; not tested with an unmerged branch.
- **Rule now:** merge plugin changes into `main` before expecting them in Claude chat, Cowork or
  `/plugin marketplace update`.

### No documented update button in Claude chat and Cowork (2026-11-14)
- **What happened:** looked for how to update a plugin added from a GitHub marketplace in
  claude.ai.
- **How confirmed:** inferred: Anthropic's help pages (searched 2026-11-14) describe updating in
  Claude Code and for organization admins, but not a user-side update button in claude.ai.
- **Rule now:** check the plugin's Skills tab for the new skill names. If they're missing,
  remove the plugin and add it again from the marketplace. Re-check the help pages, since this
  may change.

### A private marketplace repo needs GitHub access (2026-11-14)
- **What happened:** the AI-Helpers repo is private.
- **How confirmed:** inferred: Anthropic's plugin docs (2026-11-14) say to connect GitHub and
  give the Claude GitHub App access when adding a private repo as a marketplace.
- **Rule now:** when adding the marketplace, approve the GitHub connection for that repo; on
  your own computer, make sure `gh auth login` or Git sign-in works.
