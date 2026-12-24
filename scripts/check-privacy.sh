#!/usr/bin/env bash
# Finds private files and personal email addresses in files and commit messages.
# The commit author's own email is allowed: the owner chose to publish it.
#   --staged    the commit being made (pre-commit hook)
#   --message F the commit message in file F (commit-msg hook)
#   --history   every commit and every tracked file (CI)
# Never prints the address it found: CI logs are public.
set -euo pipefail
mode=${1:?use --staged, --message or --history}
private='(^|/)\.env($|\.)|^docs/private/|^\.claude/(launch|settings\.local)\.json$|(^|/)CLAUDE\.local\.md$'
example='(^|/)\.env\.(example|sample|template)$'
mail='[A-Za-z0-9._%+-]+@(gmail|googlemail|outlook|hotmail|live|yahoo|icloud|me|proton|protonmail)\.[A-Za-z.]{2,}'
# Lockfiles list package authors' addresses.
lockfiles=':!*package-lock.json :!*pnpm-lock.yaml :!*yarn.lock :!*Cargo.lock :!*poetry.lock :!*uv.lock :!*Gemfile.lock :!*go.sum'
set -f   # keep the * in those patterns for git, not the shell
fail=0
bad() { echo "privacy check: $1" >&2; fail=1; }

if [ "$mode" = --staged ]; then
  files=$(git diff --cached --name-only --diff-filter=ACMR | grep -E "$private" | grep -vE "$example" || true)
  [ -z "$files" ] || bad "private files must not be committed: $files"
  hits=$(git diff --cached -U0 --no-color | grep -E '^\+' | grep -ciE "$mail" || true)
  [ "$hits" = 0 ] || bad "a personal email address is in the staged changes. Remove it."
elif [ "$mode" = --message ]; then
  if grep -v '^#' "$2" | grep -qiE "$mail"; then bad "a personal email address is in the commit message. Remove it."; fi
else
  files=$(git log --format= --name-only HEAD | sort -u | grep -E "$private" | grep -vE "$example" || true)
  [ -z "$files" ] || bad "private files are in the history: $files"
  hits=$(git log -p -m -U0 --no-color --format='commit %h%n%B' HEAD -- . $lockfiles | awk '/^commit [0-9a-f]+$/ { c = $2 } { print c " " $0 }' | grep -iE "$mail" | cut -d' ' -f1 | sort -u | tr '\n' ' ' || true)
  [ -z "$hits" ] || bad "a personal email address appears in commit(s): $hits"
  # Messages on their own: the pathspec above leaves out commits that only touch a lockfile.
  hits=$(git log --format='commit %h%n%B' HEAD | awk '/^commit [0-9a-f]+$/ { c = $2 } { print c " " $0 }' | grep -iE "$mail" | cut -d' ' -f1 | sort -u | tr '\n' ' ' || true)
  [ -z "$hits" ] || bad "a personal email address is in the message of commit(s): $hits"
fi
exit $fail
