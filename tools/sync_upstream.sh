#!/usr/bin/env bash
# tools/sync_upstream.sh — helper to sync this fork with godotengine/godot-docs.
#
# Usage:
#   tools/sync_upstream.sh stable          # sync the tracked branch (default: stable)
#
# What it does:
#   1. Fetches the upstream branch.
#   2. Creates a backup branch of the current state.
#   3. Creates a sync/ branch and merges upstream into it.
#   4. Prints conflict info; conflicts must be resolved manually:
#      - Source .rst/.png files: take upstream (source truth).
#      - conf.py: re-apply the FORK(godot-khmer-docs) patches (search "FORK(").
#      - locales/**: never take upstream blindly; Khmer catalogs are fork-only.
#   5. After resolving, regenerate message templates and the string inventory:
#        make gettext          (or: sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot)
#        python3 tools/gen_inventory.py
#   6. Update UPSTREAM_SYNC.md / PROJECT_STATUS.md / PROGRESS.md, push, open a PR.
#
# NEVER push directly to main and never auto-merge the PR.

set -euo pipefail

BRANCH="${1:-stable}"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

DATE="$(date -u +%Y-%m-%d)"
OLD_COMMIT="$(git rev-parse HEAD)"

git fetch upstream "$BRANCH"
NEW_COMMIT="$(git rev-parse "upstream/$BRANCH")"

if [ "$OLD_COMMIT" = "$NEW_COMMIT" ] || git merge-base --is-ancestor "$NEW_COMMIT" HEAD; then
    echo "Already up to date with upstream/$BRANCH ($NEW_COMMIT)."
    exit 0
fi

echo "Upstream moved:"
echo "  tracked branch : $BRANCH"
echo "  old source ref : $(git rev-parse "SYNC_OLD_${BRANCH}" 2>/dev/null || echo 'see UPSTREAM_SYNC.md')"
echo "  new source ref : $NEW_COMMIT"
git log --oneline "HEAD..upstream/$BRANCH" | head -50
echo "..."
echo "Total new upstream commits: $(git rev-list --count "HEAD..upstream/$BRANCH")"
echo "Changed files: $(git diff --name-only "HEAD...upstream/$BRANCH" | wc -l)"

BACKUP="backup/pre-sync-${DATE}"
git branch "$BACKUP" HEAD
echo "Backup branch created: $BACKUP"

SYNC_BRANCH="sync/upstream-${BRANCH}-${DATE}"
git checkout -b "$SYNC_BRANCH"
if git merge --no-ff -m "Merge upstream godot-docs $BRANCH @ ${NEW_COMMIT:0:8}" "upstream/$BRANCH"; then
    echo "Merge clean. Now regenerate catalogs:"
    echo "  sphinx-build -b gettext -j2 -d _build/gettext-doctrees . locales/pot && python3 tools/gen_inventory.py"
else
    echo "CONFLICTS — resolve manually (see comments at top of this script):"
    git status --short | grep -E '^(UU|AA|DD|AU|UA|DU|UD)' || true
fi
