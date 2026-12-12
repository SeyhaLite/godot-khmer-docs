#!/usr/bin/env python3
"""Download Kantumruy Pro font files for offline Khmer documentation builds.

Fetches Regular (400), Medium (500), and Bold (700) TrueType fonts from the
official google/fonts repository into `_static/css/fonts/` so offline builds
(APK, EXE, MSI, DEB) render Khmer script without internet access.

Idempotent: existing non-empty font files are skipped and the script exits 0.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
import shutil
import sys
import urllib.error
import urllib.request

LOGGER = logging.getLogger("fetch-khmer-font")

BASE_URL = "https://raw.githubusercontent.com/google/fonts/main/ofl/kantumruypro/static"
FONT_FILES = (
    "KantumruyPro-Regular.ttf",
    "KantumruyPro-Medium.ttf",
    "KantumruyPro-Bold.ttf",
)
DEFAULT_FONT_DIR = Path(__file__).resolve().parent.parent / "_static" / "css" / "fonts"


def download_font(url: str, dest: Path, timeout: int = 30) -> None:
    """Download a single font file atomically via a temporary file."""
    tmp_path = dest.with_suffix(dest.suffix + ".tmp")
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "godot-docs-fetch-khmer-font/1.0"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            if response.status != 200:
                raise urllib.error.HTTPError(
                    url, response.status, response.reason, response.headers, None
                )
            with tmp_path.open("wb") as out_file:
                shutil.copyfileobj(response, out_file)
        if tmp_path.stat().st_size == 0:
            raise ValueError(f"Downloaded file is empty: {url}")
        tmp_path.replace(dest)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise


def fetch_fonts(font_dir: Path, force: bool = False, timeout: int = 30) -> int:
    """Ensure all Kantumruy Pro font files exist in `font_dir`."""
    font_dir.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    skipped = 0

    for filename in FONT_FILES:
        dest = font_dir / filename
        if not force and dest.is_file() and dest.stat().st_size > 0:
            LOGGER.info("Already exists, skipping: %s", dest)
            skipped += 1
            continue

        url = f"{BASE_URL}/{filename}"
        LOGGER.info("Downloading %s -> %s", url, dest)
        download_font(url, dest, timeout=timeout)
        LOGGER.info("Saved %s (%d bytes)", dest.name, dest.stat().st_size)
        downloaded += 1

    LOGGER.info(
        "Kantumruy Pro font check complete (downloaded=%d, skipped=%d, dir=%s)",
        downloaded,
        skipped,
        font_dir,
    )
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download Kantumruy Pro font files into _static/css/fonts/ for offline builds."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_FONT_DIR,
        help=f"Destination directory for font files (default: {DEFAULT_FONT_DIR})",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download font files even if they already exist.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="HTTP request timeout in seconds (default: 30).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="[%(levelname)s] %(name)s: %(message)s",
    )
    args = parse_args(argv)
    try:
        return fetch_fonts(args.output_dir, force=args.force, timeout=args.timeout)
    except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as exc:
        LOGGER.error("Failed to fetch Kantumruy Pro fonts: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
