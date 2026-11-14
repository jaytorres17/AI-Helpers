# Claude Code cloud sessions

### Scripts from someone else's repo are blocked (2026-11-14)
- **What happened:** running the Department of Internal Arguments installer (`scripts/install.py`,
  even in preview mode) from a freshly cloned public repo was refused by the session's safety
  check.
- **How confirmed:** verified: refused in a claude.ai/code session on 2026-11-14.
- **Rule now:** don't try to get around it. Read the project's docs and files instead, copy the
  plain files you need, or run the script yourself on your own computer after reading it.

### Public repos can be read without attaching them (2026-11-14)
- **What happened:** cloning a public GitHub repo worked without adding it to the session, but
  pushing, issues and pull requests on it weren't available.
- **How confirmed:** verified: in a claude.ai/code session on 2026-11-14.
- **Rule now:** for reading or copying a public repo, just clone it. To push or open pull requests
  on it, fork it to your account (or attach it with push access).
