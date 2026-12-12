#!/usr/bin/env bash

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
DEFAULT_TAG="v1.0.0"
PUSH_TAG="${PUSH_TAG:-false}"
RELEASE_TAG="${RELEASE_TAG:-$DEFAULT_TAG}"
COMMIT_MSG="${COMMIT_MSG:-Clean repository sync}"

usage() {
  cat <<EOF
Usage: GITHUB_TOKEN=<pat> GITHUB_REPO="username/repo" $0 [--with-tag [tag]]

Environment variables:
  GITHUB_TOKEN   Required. GitHub Personal Access Token (never hardcoded).
  GITHUB_REPO    Required. Target repository in "username/repo" format.
  PUSH_TAG       Optional. Set to "true" to push a release tag (default: false).
  RELEASE_TAG    Optional. Tag name to push when enabled (default: $DEFAULT_TAG).
  COMMIT_MSG     Optional. Commit message if changes are committed.

Options:
  --with-tag [tag]  Create/update and push tag (defaults to $DEFAULT_TAG) to trigger Release workflow.
  -h, --help        Show this help message.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --with-tag)
      PUSH_TAG="true"
      if [[ $# -gt 1 && "$2" != -* ]]; then
        RELEASE_TAG="$2"
        shift
      fi
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ -z "${GITHUB_TOKEN:-}" ]]; then
  echo "Error: GITHUB_TOKEN environment variable is required." >&2
  usage >&2
  exit 1
fi

if [[ -z "${GITHUB_REPO:-}" || ! "$GITHUB_REPO" =~ ^[^/]+/[^/]+$ ]]; then
  echo "Error: GITHUB_REPO must be set in \"username/repo\" format." >&2
  usage >&2
  exit 1
fi

CLEAN_REMOTE_URL="https://github.com/${GITHUB_REPO}.git"
AUTH_REMOTE_URL="https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPO}.git"

cd "$REPO_ROOT"

strip_token_from_remote() {
  if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    if git remote get-url origin >/dev/null 2>&1; then
      git remote set-url origin "$CLEAN_REMOTE_URL"
    fi
  fi
}

trap strip_token_from_remote EXIT

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Initializing clean Git repository on branch main..."
  git init -b main
else
  current_branch="$(git symbolic-ref --short HEAD 2>/dev/null || true)"
  if [[ "$current_branch" != "main" ]]; then
    echo "Switching to clean main branch..."
    git checkout -B main
  fi
fi

echo "Staging all files..."
git add -A

if ! git rev-parse --verify HEAD >/dev/null 2>&1 || [[ -n "$(git status --porcelain)" ]]; then
  echo "Committing files to main..."
  git commit -m "$COMMIT_MSG"
else
  echo "Working tree already clean on main; proceeding with existing commit."
fi

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "$AUTH_REMOTE_URL"
else
  git remote add origin "$AUTH_REMOTE_URL"
fi

echo "Force-pushing main to $CLEAN_REMOTE_URL..."
git push --force -u origin main

if [[ "$PUSH_TAG" != "true" && -t 0 ]]; then
  read -r -p "Push tag '$RELEASE_TAG' to trigger the Release workflow? [y/N] " reply
  if [[ "$reply" =~ ^[Yy]$ ]]; then
    PUSH_TAG="true"
  fi
fi

if [[ "$PUSH_TAG" == "true" ]]; then
  echo "Tagging and pushing $RELEASE_TAG..."
  git tag -f "$RELEASE_TAG"
  git push --force origin "$RELEASE_TAG"
fi

strip_token_from_remote
trap - EXIT

echo "Token stripped from .git/config (origin set to $CLEAN_REMOTE_URL)."
echo "Push complete."
