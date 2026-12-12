#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

HTML_SRC="${HTML_SRC:-$REPO_ROOT/_build/html}"
ASSETS_WWW="$SCRIPT_DIR/app/src/main/assets/www"
GRADLE_TASK="assembleDebug"

if [[ "${1:-}" == "--release" ]]; then
    GRADLE_TASK="assembleRelease"
fi

log() {
    printf '[android-build] %s\n' "$*"
}

if [[ ! -d "$HTML_SRC" || ! -f "$HTML_SRC/index.html" ]]; then
    log "ERROR: Built Sphinx HTML docs not found at: $HTML_SRC"
    log "Build the docs first (e.g. 'make html') or set HTML_SRC=/path/to/html."
    exit 1
fi

log "Syncing Sphinx HTML from $HTML_SRC -> $ASSETS_WWW"
rm -rf "$ASSETS_WWW"
mkdir -p "$ASSETS_WWW"
cp -a "$HTML_SRC/." "$ASSETS_WWW/"

log "Stripping Sphinx build metadata (.buildinfo, .doctrees)"
find "$ASSETS_WWW" \( -name ".buildinfo" -o -name ".doctrees" \) -exec rm -rf {} +

ASSET_SIZE="$(du -sh "$ASSETS_WWW" | cut -f1)"
log "Packaged web assets size: $ASSET_SIZE"

cd "$SCRIPT_DIR"

GRADLE_CMD=""
if [[ -x "$SCRIPT_DIR/gradlew" ]]; then
    GRADLE_CMD="$SCRIPT_DIR/gradlew"
elif command -v gradle >/dev/null 2>&1; then
    log "No gradlew found; attempting to generate Gradle wrapper using system gradle..."
    if gradle wrapper --gradle-version 8.5 --no-daemon; then
        chmod +x "$SCRIPT_DIR/gradlew"
        GRADLE_CMD="$SCRIPT_DIR/gradlew"
    else
        log "Wrapper generation failed; falling back to system gradle."
        GRADLE_CMD="gradle"
    fi
else
    log "ERROR: Neither ./gradlew nor system 'gradle' is available in PATH."
    exit 1
fi

log "Running $GRADLE_CMD $GRADLE_TASK --no-daemon"
"$GRADLE_CMD" "$GRADLE_TASK" --no-daemon

log "Build complete. Generated APK(s):"
find "$SCRIPT_DIR/app/build/outputs/apk" -type f -name "*.apk" -print
