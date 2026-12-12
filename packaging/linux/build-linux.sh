#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

VERSION="${VERSION:-4.7.0}"
HTML_DIR="${HTML_DIR:-$REPO_ROOT/_build/html}"
OUT_DIR="${OUT_DIR:-$REPO_ROOT/dist/linux}"

usage() {
    cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Build Ubuntu/Debian .deb and portable Linux .tar.gz packages for Godot Docs (Khmer).

Options:
  --version <ver>     Package version (default: $VERSION)
  --html-dir <path>   Path to built Sphinx HTML directory (default: $HTML_DIR)
  --out-dir <path>    Output directory for packages (default: $OUT_DIR)
  -h, --help          Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --version)
            VERSION="$2"
            shift 2
            ;;
        --html-dir)
            HTML_DIR="$2"
            shift 2
            ;;
        --out-dir)
            OUT_DIR="$2"
            shift 2
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Error: Unknown option: $1" >&2
            usage >&2
            exit 1
            ;;
    esac
done

if [[ ! -d "$HTML_DIR" ]]; then
    echo "Error: HTML build directory not found: $HTML_DIR" >&2
    echo "Build the Sphinx HTML docs first (e.g. 'make html') or pass --html-dir <path>." >&2
    exit 1
fi

for cmd in dpkg-deb tar gzip du cp chmod find; do
    if ! command -v "$cmd" >/dev/null 2>&1; then
        echo "Error: Required command '$cmd' not found." >&2
        exit 1
    fi
done

mkdir -p "$OUT_DIR"

WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT

DEB_NAME="godot-docs-khmer_${VERSION}_all.deb"
DEB_PATH="$OUT_DIR/$DEB_NAME"
DEB_STAGE="$WORK_DIR/deb-pkg"

TAR_STEM="godot-docs-khmer-${VERSION}-linux"
TAR_NAME="${TAR_STEM}.tar.gz"
TAR_PATH="$OUT_DIR/$TAR_NAME"
TAR_STAGE="$WORK_DIR/$TAR_STEM"

echo "==> Staging .deb package ($DEB_NAME)..."
mkdir -p \
    "$DEB_STAGE/DEBIAN" \
    "$DEB_STAGE/usr/local/bin" \
    "$DEB_STAGE/usr/share/applications" \
    "$DEB_STAGE/opt/godot-docs-khmer/html"

install -m 0755 "$SCRIPT_DIR/godot-docs-khmer" "$DEB_STAGE/usr/local/bin/godot-docs-khmer"
install -m 0644 "$SCRIPT_DIR/godot-docs-khmer.desktop" "$DEB_STAGE/usr/share/applications/godot-docs-khmer.desktop"

if [[ -f "$SCRIPT_DIR/godot-docs-khmer.png" ]]; then
    mkdir -p "$DEB_STAGE/usr/share/icons/hicolor/256x256/apps"
    install -m 0644 "$SCRIPT_DIR/godot-docs-khmer.png" "$DEB_STAGE/usr/share/icons/hicolor/256x256/apps/godot-docs-khmer.png"
elif [[ -f "$REPO_ROOT/img/docs_logo.svg" ]]; then
    mkdir -p "$DEB_STAGE/usr/share/icons/hicolor/scalable/apps"
    install -m 0644 "$REPO_ROOT/img/docs_logo.svg" "$DEB_STAGE/usr/share/icons/hicolor/scalable/apps/godot-docs-khmer.svg"
fi

cp -a "$HTML_DIR/." "$DEB_STAGE/opt/godot-docs-khmer/html/"
find "$DEB_STAGE/opt/godot-docs-khmer/html" -type d -exec chmod 0755 {} +
find "$DEB_STAGE/opt/godot-docs-khmer/html" -type f -exec chmod 0644 {} +

INSTALLED_SIZE_KB="$(du -sk "$DEB_STAGE" | awk '{print $1}')"

cat > "$DEB_STAGE/DEBIAN/control" <<EOF
Package: godot-docs-khmer
Version: $VERSION
Section: doc
Priority: optional
Architecture: all
Maintainer: Godot Docs Khmer Contributors <docs@godotengine.org>
Depends: python3, xdg-utils
Installed-Size: $INSTALLED_SIZE_KB
Description: Offline Godot Engine Documentation (Khmer)
 Local offline Sphinx HTML documentation for Godot Engine in Khmer.
 Includes a local HTTP server launcher on 127.0.0.1 so Sphinx search
 and bundled offline Khmer fonts work reliably without internet access.
EOF
chmod 0644 "$DEB_STAGE/DEBIAN/control"

if dpkg-deb --help 2>&1 | grep -q -- '--root-owner-group'; then
    dpkg-deb --build --root-owner-group "$DEB_STAGE" "$DEB_PATH"
else
    dpkg-deb --build "$DEB_STAGE" "$DEB_PATH"
fi

echo "==> Verifying .deb with dpkg-deb --info..."
dpkg-deb --info "$DEB_PATH"

echo "==> Verifying .deb with dpkg-deb --contents (first 30 entries)..."
dpkg-deb --contents "$DEB_PATH" | sed -n '1,30p'

echo "==> Staging portable Linux tarball ($TAR_NAME)..."
mkdir -p "$TAR_STAGE/html"
install -m 0755 "$SCRIPT_DIR/godot-docs-khmer" "$TAR_STAGE/godot-docs-khmer"
install -m 0644 "$SCRIPT_DIR/godot-docs-khmer.desktop" "$TAR_STAGE/godot-docs-khmer.desktop"
cp -a "$HTML_DIR/." "$TAR_STAGE/html/"
find "$TAR_STAGE/html" -type d -exec chmod 0755 {} +
find "$TAR_STAGE/html" -type f -exec chmod 0644 {} +

cat > "$TAR_STAGE/run.sh" <<'EOF'
#!/usr/bin/env sh
set -eu
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
exec "$SCRIPT_DIR/godot-docs-khmer" --dir "$SCRIPT_DIR/html" "$@"
EOF
chmod 0755 "$TAR_STAGE/run.sh"

tar -C "$WORK_DIR" -czf "$TAR_PATH" "$TAR_STEM"

echo "==> Build complete:"
echo "  DEB:     $DEB_PATH"
echo "  TAR.GZ:  $TAR_PATH"
