#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
UPSTREAM_URL="https://github.com/godotengine/godot-docs.git"
VERIFY_SCRIPT="_tools/verify-khmer-docs.py"

cd "$REPO_ROOT"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Error: $REPO_ROOT is not a Git repository." >&2
  echo "Initialize Git first (e.g., git init -b main) before syncing upstream." >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "Error: Working tree has uncommitted changes." >&2
  echo "Please commit or stash your changes before merging upstream/master." >&2
  exit 1
fi

if ! git remote get-url upstream >/dev/null 2>&1; then
  echo "Adding upstream remote: $UPSTREAM_URL"
  git remote add upstream "$UPSTREAM_URL"
else
  echo "Using existing upstream remote: $(git remote get-url upstream)"
fi

echo "Fetching upstream/master..."
git fetch upstream master

echo "Merging upstream/master (--no-commit --no-ff)..."
set +e
git merge upstream/master --no-commit --no-ff
merge_exit=$?
set -e

if [[ $merge_exit -ne 0 ]]; then
  echo "" >&2
  echo "Merge conflicts detected while merging upstream/master." >&2
  echo "Safe merge guidance:" >&2
  echo "  1. Inspect conflicted files: git status" >&2
  echo "  2. Resolve conflicts, preserving Khmer translations where appropriate." >&2
  echo "  3. Stage resolved files:     git add <file>" >&2
  echo "  4. Re-run verification:      python3 $VERIFY_SCRIPT --pre-build" >&2
  echo "  5. Complete the merge:       git commit" >&2
  echo "  Or abort the merge entirely: git merge --abort" >&2
  exit $merge_exit
fi

echo "Merge staged cleanly (not yet committed)."

if [[ -f "$VERIFY_SCRIPT" ]]; then
  echo "Running Khmer docs pre-build verification..."
  python3 "$VERIFY_SCRIPT" --pre-build
  echo "Verification passed."
else
  echo "Warning: $VERIFY_SCRIPT not found; skipping pre-build verification." >&2
fi

echo ""
echo "Next steps:"
echo "  Review staged changes: git diff --cached --stat"
echo "  Commit the merge:      git commit -m \"Merge upstream/master\""
