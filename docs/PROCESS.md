# How we work on this project

It applies to people and AI sessions alike.

## Set up once per copy

1. Turn on the hooks: `git config core.hooksPath .githooks`.
2. `brew install gitleaks` (once per computer). Commits are refused without it.
3. Install Claude Code and sign in. The review before each push uses it.

## Every change

1. **One task per session, one session per branch.** `git fetch` first. Two sessions must not work on the same files.
2. **Bugs start with a failing test.**
3. **Run the checks:** `uv run ruff check .` and `uv run pytest`.
4. **Commit.** The hooks check for secrets, private files and personal emails.
5. **Review.** `scripts/review.sh`, or just push. Fix every 🟥; mention the 🟨 and ⬜.
6. **Push, then wait for CI to be green** before merging to the main branch.
7. **Report briefly:** what works, what to try, what is risky or untested.

## What runs when

| When | What | If it fails |
|---|---|---|
| Every commit | Secrets, private files, personal emails (change, message; the author's own email is allowed) | Commit refused |
| Every push | Independent review by Opus (`.claude/agents/code-reviewer.md`), on your computer and your Claude subscription | Push refused |
| Every push, on GitHub | Build, tests, full-history secret and privacy scan | Don't merge |

**Emergency skip:** `SKIP_REVIEW=1 git push`, and say so in the summary. Never use `--no-verify`.

## Private notes

Put plans that shouldn't be public in `docs/private/` (gitignored and blocked by the hook). They exist only on your computer, so back them up.
