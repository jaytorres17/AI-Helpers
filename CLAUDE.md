# AI-Helpers: notes for Claude

This repo is a personal toolkit: the `ai-helpers` plugin (`plugins/ai-helpers/`), a plugin
marketplace (`.claude-plugin/marketplace.json`), and pinned upstream copies (`upstream/`, don't
edit those by hand; use `scripts/update-upstream.sh`).

## When you change the plugin
1. Edit the skills or agents, then bump `version` in `plugins/ai-helpers/.claude-plugin/plugin.json`.
2. Update `docs/quick-reference.html`: one card per skill (`data-skill="<name>"`), the
   `ai-helpers-version` meta tag, the visible "ai-helpers vX.Y.Z" stamp, and the "Updated" date.
3. Run the checks:
   - `python3 scripts/check-quick-reference.py` (must print "current")
   - `python3 scripts/check-repo.py` (version bump, plugin shape, upstream copies, links)
   - `claude plugin validate plugins/ai-helpers` and `claude plugin validate .`
4. **Republish the quick-reference artifact to the same link**, from `docs/quick-reference.html`:
   https://claude.ai/artifact/5cS4biHpUhK4P9AE1vcWCQ
   Read it first with the Artifact tool's `read` action, then publish with that `url`. Don't
   create a new artifact, because the user has bookmarked this link.
5. Update the README if what a skill does has changed.

The `Checks` GitHub workflow (`.github/workflows/checks.yml`) runs the two scripts plus a
gitleaks secret scan on every pull request and push to `main`. Third-party actions are pinned
to exact commits; keep it that way when updating them.
