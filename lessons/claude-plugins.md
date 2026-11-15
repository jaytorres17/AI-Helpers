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

### A cloud session can load an older copy of the plugin (2026-11-14)
- **What happened:** after v0.5.1 was merged, a claude.ai/code cloud session still loaded
  ai-helpers **0.4.0** (even after the session restarted), while Claude chat on the same account
  reported **0.5.1**.
- **How confirmed:** verified: the session's synced `plugin.json` said 0.4.0, and the owner
  asked the guide skill in chat, which said 0.5.1 (2026-11-14).
- **Rule now:** "installed" isn't one thing. Ask the `guide` skill "what version of ai-helpers is
  installed?" in the place you're about to work, and start a new cloud session if it's behind.

### Cowork runs plugin agents; plain chat doesn't (as far as the docs say) (2026-11-15)
- **What happened:** the guide said agents were "Claude Code only". Checking before answering the
  owner's question showed that was wrong for Cowork.
- **How confirmed:** inferred from Anthropic's docs (2026-11-15): the Cowork product guide says
  plugins can bundle subagents that each run in their own context window with their own tools
  and permissions, and Cowork's plugin layout includes `agents/`. Not yet tested by running an
  ai-helpers agent in Cowork. No source says plain chat runs plugin agents.
- **Rule now:** say "agents work in Claude Code and Cowork". Mark this verified after the first
  real Cowork run.
