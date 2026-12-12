#!/usr/bin/env python3
"""Download Kantumruy Pro font files for offline Khmer documentation builds.

Fetches the variable KantumruyPro[wght].ttf from the official google/fonts
repository (with Google Fonts CSS2 API fallback) into `_static/css/fonts/`
and populates KantumruyPro-Regular.ttf, KantumruyPro-Medium.ttf, and
KantumruyPro-Bold.ttf so offline builds (APK, EXE, MSI, DEB) render Khmer
script without internet access.

Idempotent: existing non-empty font files are skipped and the script exits 0.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
import re
import shutil
import sys
import urllib.error
import urllib.request

LOGGER = logging.getLogger("fetch-khmer-font")

VARIABLE_FONT_URLS = (
    "https://raw.githubusercontent.com/google/fonts/main/ofl/kantumruypro/KantumruyPro%5Bwght%5D.ttf",
    "https://github.com/google/fonts/raw/main/ofl/kantumruypro/KantumruyPro%5Bwght%5D.ttf",
)
GOOGLE_FONTS_CSS_URL = "https://fonts.googleapis.com/css2?family=Kantumruy+Pro:wght@400;500;700"

FONT_FILES = (
    "KantumruyPro-Regular.ttf",
    "KantumruyPro-Medium.ttf",
    "KantumruyPro-Bold.ttf",
)
DEFAULT_FONT_DIR = Path(__file__).resolve().parent.parent / "_static" / "css" / "fonts"


def download_binary(url: str, dest: Path, timeout: int = 30) -> None:
    """Download a binary file atomically via a temporary file."""
    tmp_path = dest.with_suffix(dest.suffix + ".tmp")
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; godot-docs-khmer/1.0)"},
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


def fetch_via_css_api(font_dir: Path, timeout: int = 30) -> bool:
    """Fallback: parse TTF URL from Google Fonts CSS2 API."""
    req = urllib.request.Request(
        GOOGLE_FONTS_CSS_URL,
        headers={"User-Agent": "curl/8.0.0"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        css = resp.read().decode("utf-8", errors="replace")
    urls = re.findall(r"url\((https://[^)]+\.ttf)\)", css)
    if not urls:
        return False
    master = font_dir / FONT_FILES[0]
    download_binary(urls[0], master, timeout=timeout)
    for extra in FONT_FILES[1:]:
        shutil.copy2(master, font_dir / extra)
    return True


def fetch_fonts(font_dir: Path, force: bool = False, timeout: int = 30) -> int:
    """Ensure all Kantumruy Pro font files exist in `font_dir`."""
    font_dir.mkdir(parents=True, exist_ok=True)
    missing = [
        font_dir / f
        for f in FONT_FILES
        if force or not (font_dir / f).is_file() or (font_dir / f).stat().st_size == 0
    ]
    if not missing:
        LOGGER.info("All Kantumruy Pro font files already exist in %s", font_dir)
        return 0

    master = font_dir / FONT_FILES[0]
    last_err: Exception | None = None
    downloaded = False

    for url in VARIABLE_FONT_URLS:
        try:
            LOGGER.info("Downloading variable font %s -> %s", url, master)
            download_binary(url, master, timeout=timeout)
            for extra in FONT_FILES[1:]:
                shutil.copy2(master, font_dir / extra)
            downloaded = True
            break
        except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as exc:
            LOGGER.warning("Mirror failed (%s): %s", url, exc)
            last_err = exc

    if not downloaded:
        try:
            LOGGER.info("Trying Google Fonts CSS2 fallback...")
            downloaded = fetch_via_css_api(font_dir, timeout=timeout)
        except (urllib.error.URLError, urllib.error.HTTPError, OSError, ValueError) as exc:
            last_err = exc

    if not downloaded:
        raise RuntimeError(f"All font download sources failed: {last_err}")

    for f in FONT_FILES:
        p = font_dir / f
        LOGGER.info("Ready: %s (%d bytes)", p.name, p.stat().st_size)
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
    except Exception as exc:
        LOGGER.error("Failed to fetch Kantumruy Pro fonts: %s", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
