#!/usr/bin/env python3
"""Verification script for the Khmer (km) Godot documentation.

Supports two modes (stdlib only):
  --pre-build               Verify source .rst files, conf.py, versions.html, and custom.css (default)
  --post-build <html_dir>   Verify built Sphinx HTML output in <html_dir>
"""

import argparse
import ast
import os
from pathlib import Path
import re
import sys

KHMER_RE = re.compile(r"[\u1780-\u17FF]")
RST_ADORNMENT_CHARS = set("=-`:\'\"~^_*+#<>")
HTML_LANG_KM_RE = re.compile(r"<html\b[^>]*\blang=[\"']km[\"']", re.IGNORECASE)
KANTUMRUY_RE = re.compile(r"Kantumruy[\s+]Pro", re.IGNORECASE)


def check_rst_files(repo_root: Path) -> tuple[bool, list[str]]:
    rst_files = sorted(repo_root.rglob("*.rst"))
    if not rst_files:
        return False, ["No .rst files found in repository."]

    bad_utf8: list[str] = []
    empty_files: list[str] = []
    classes_without_khmer: list[str] = []
    short_underlines: list[str] = []

    classes_dir = repo_root / "classes"
    classes_count = 0

    for rst_path in rst_files:
        rel_path = rst_path.relative_to(repo_root)
        try:
            content = rst_path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            bad_utf8.append(f"{rel_path}: {exc}")
            continue

        if not content.strip():
            empty_files.append(str(rel_path))
            continue

        if rst_path.parent == classes_dir:
            classes_count += 1
            if not KHMER_RE.search(content):
                classes_without_khmer.append(str(rel_path))

        lines = content.splitlines()
        in_indented_block = False
        block_base_indent = 0

        for i in range(1, len(lines)):
            prev_line = lines[i - 1]
            curr_line = lines[i]
            prev_stripped = prev_line.strip()
            curr_stripped = curr_line.strip()

            # Track indented literal/code blocks so code snippets aren't misread as headings
            if prev_stripped.endswith("::") or prev_stripped.startswith(".. code-block::"):
                in_indented_block = True
                block_base_indent = len(prev_line) - len(prev_line.lstrip())
                continue

            if in_indented_block:
                if curr_stripped:
                    curr_indent = len(curr_line) - len(curr_line.lstrip())
                    if curr_indent <= block_base_indent:
                        in_indented_block = False
                    else:
                        continue
                else:
                    continue

            # Ignore literal block marker '::' and lines shorter than 2 chars
            if curr_stripped == "::" or len(curr_stripped) < 2:
                continue

            # Must be a uniform adornment line at column 0
            if curr_line != curr_stripped:
                continue
            if len(set(curr_stripped)) != 1 or curr_stripped[0] not in RST_ADORNMENT_CHARS:
                continue

            # Previous line must be a plausible heading line
            if not prev_stripped:
                continue
            if len(set(prev_stripped)) == 1 and prev_stripped[0] in RST_ADORNMENT_CHARS:
                continue
            if prev_stripped.startswith(("..", ":", "|", "+")):
                continue

            heading_len = len(prev_line.rstrip())
            underline_len = len(curr_stripped)
            if underline_len < heading_len:
                short_underlines.append(
                    f"{rel_path}:{i + 1}: underline ({underline_len}) < heading ({heading_len}): {prev_line.rstrip()!r}"
                )

    errors: list[str] = []
    if bad_utf8:
        errors.append(f"Invalid UTF-8 in {len(bad_utf8)} .rst file(s): {bad_utf8[:5]}")
    if empty_files:
        errors.append(f"Empty .rst file(s) ({len(empty_files)}): {empty_files[:5]}")
    if classes_count == 0:
        errors.append("No .rst files found in classes/.")
    elif classes_without_khmer:
        errors.append(
            f"{len(classes_without_khmer)} classes/*.rst file(s) lack Khmer characters: {classes_without_khmer[:5]}"
        )
    if short_underlines:
        errors.append(
            f"{len(short_underlines)} reST heading underline(s) shorter than heading: {short_underlines[:5]}"
        )

    details = [
        f"Checked {len(rst_files)} .rst files: UTF-8 valid={len(rst_files) - len(bad_utf8)}/{len(rst_files)}, non-empty={len(rst_files) - len(empty_files)}/{len(rst_files)}",
        f"Checked {classes_count} classes/*.rst files: Khmer characters present={classes_count - len(classes_without_khmer)}/{classes_count}",
        f"Checked reST heading underlines: short underlines={len(short_underlines)}",
    ]
    return len(errors) == 0, details if not errors else details + errors


def check_conf_py(repo_root: Path) -> tuple[bool, list[str]]:
    conf_path = repo_root / "conf.py"
    if not conf_path.is_file():
        return False, ["conf.py not found."]

    try:
        tree = ast.parse(conf_path.read_text(encoding="utf-8"), filename=str(conf_path))
    except Exception as exc:
        return False, [f"Failed to parse conf.py: {exc}"]

    supported_langs = None
    default_lang = None

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "supported_languages":
                    try:
                        val = ast.literal_eval(node.value)
                        if isinstance(val, dict):
                            supported_langs = set(val.keys())
                    except Exception:
                        pass
                elif isinstance(target, ast.Name) and target.id == "language":
                    if isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
                        default_lang = node.value.value
                    elif isinstance(node.value, ast.Call):
                        # Match os.getenv("READTHEDOCS_LANGUAGE", "km")
                        func = node.value.func
                        if (
                            isinstance(func, ast.Attribute)
                            and func.attr in ("getenv", "get")
                            and len(node.value.args) >= 2
                            and isinstance(node.value.args[1], ast.Constant)
                            and isinstance(node.value.args[1].value, str)
                        ):
                            default_lang = node.value.args[1].value

    errors: list[str] = []
    if supported_langs != {"en", "km"}:
        errors.append(f"conf.py supported_languages expected {{'en', 'km'}}, got {supported_langs!r}")
    if default_lang != "km":
        errors.append(f"conf.py default language expected 'km', got {default_lang!r}")

    if errors:
        return False, errors
    return True, [f"conf.py verified: supported_languages={sorted(supported_langs)}, default language={default_lang!r}"]


def check_versions_html(repo_root: Path) -> tuple[bool, list[str]]:
    versions_path = repo_root / "_templates" / "versions.html"
    if not versions_path.is_file():
        return False, ["_templates/versions.html not found."]

    content = versions_path.read_text(encoding="utf-8")
    match = re.search(r"listed_languages\s*=\s*\(\s*(\{[^}]+\})\s*\)\.items\(\)", content)
    if not match:
        return False, ["Could not find listed_languages dictionary in _templates/versions.html."]

    try:
        lang_dict = ast.literal_eval(match.group(1))
    except Exception as exc:
        return False, [f"Failed to parse listed_languages in _templates/versions.html: {exc}"]

    if not isinstance(lang_dict, dict) or set(lang_dict.keys()) != {"km", "en"}:
        return False, [f"_templates/versions.html listed_languages expected {{'km', 'en'}}, got {lang_dict!r}"]

    return True, [f"_templates/versions.html verified: listed_languages={list(lang_dict.keys())}"]


def check_custom_css(repo_root: Path) -> tuple[bool, list[str]]:
    css_path = repo_root / "_static" / "css" / "custom.css"
    if not css_path.is_file():
        return False, ["_static/css/custom.css not found."]

    content = css_path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not KANTUMRUY_RE.search(content):
        errors.append("_static/css/custom.css missing Kantumruy Pro font reference.")
    if 'html[lang="km"]' not in content and "html[lang='km']" not in content:
        errors.append('_static/css/custom.css missing html[lang="km"] rules.')

    if errors:
        return False, errors
    return True, ['_static/css/custom.css verified: Kantumruy Pro and html[lang="km"] rules present']


def run_pre_build(repo_root: Path) -> int:
    print(f"Running --pre-build verification on: {repo_root}")
    checks = [
        ("reST files & Khmer content", check_rst_files(repo_root)),
        ("conf.py language config", check_conf_py(repo_root)),
        ("_templates/versions.html", check_versions_html(repo_root)),
        ("_static/css/custom.css", check_custom_css(repo_root)),
    ]

    all_passed = True
    for name, (passed, messages) in checks:
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name}")
        for msg in messages:
            print(f"  - {msg}")
        if not passed:
            all_passed = False

    return 0 if all_passed else 1


def run_post_build(html_dir: Path) -> int:
    print(f"Running --post-build verification on: {html_dir}")
    if not html_dir.is_dir():
        print(f"[FAIL] HTML output directory does not exist: {html_dir}")
        return 1

    errors: list[str] = []
    details: list[str] = []

    index_path = html_dir / "index.html"
    if not index_path.is_file() or index_path.stat().st_size == 0:
        errors.append("index.html is missing or empty.")
    else:
        index_text = index_path.read_text(encoding="utf-8", errors="replace")
        if not HTML_LANG_KM_RE.search(index_text):
            errors.append('index.html does not declare html lang="km".')
        else:
            details.append('index.html exists and declares lang="km".')

    searchindex_path = html_dir / "searchindex.js"
    if not searchindex_path.is_file() or searchindex_path.stat().st_size == 0:
        errors.append("searchindex.js is missing or empty.")
    else:
        details.append(f"searchindex.js exists ({searchindex_path.stat().st_size} bytes).")

    # Check Kantumruy Pro reference in built CSS or HTML
    css_candidates = list((html_dir / "_static").rglob("*.css")) if (html_dir / "_static").is_dir() else []
    kantumruy_found = False
    for css_file in css_candidates:
        try:
            if KANTUMRUY_RE.search(css_file.read_text(encoding="utf-8", errors="replace")):
                kantumruy_found = True
                details.append(f"Kantumruy Pro reference found in {css_file.relative_to(html_dir)}.")
                break
        except OSError:
            continue
    if not kantumruy_found and index_path.is_file():
        if KANTUMRUY_RE.search(index_path.read_text(encoding="utf-8", errors="replace")):
            kantumruy_found = True
            details.append("Kantumruy Pro reference found in index.html.")
    if not kantumruy_found:
        errors.append("No Kantumruy Pro CSS/font reference found in built HTML or _static CSS.")

    # Check all HTML files for broken/empty pages
    html_files = sorted(html_dir.rglob("*.html"))
    broken_html: list[str] = []
    for html_file in html_files:
        rel = html_file.relative_to(html_dir)
        try:
            text = html_file.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            broken_html.append(f"{rel}: invalid UTF-8 ({exc})")
            continue
        stripped = text.strip()
        if not stripped or "<html" not in stripped.lower():
            broken_html.append(f"{rel}: empty or missing <html> tag")

    if not html_files:
        errors.append("No .html files found in build output.")
    elif broken_html:
        errors.append(f"{len(broken_html)} broken/empty HTML page(s): {broken_html[:5]}")
    else:
        details.append(f"All {len(html_files)} HTML pages are non-empty and valid.")

    for msg in details:
        print(f"[PASS] {msg}")
    for err in errors:
        print(f"[FAIL] {err}")

    return 0 if not errors else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify Khmer (km) Godot documentation source and built HTML output."
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--pre-build",
        action="store_true",
        help="Verify source .rst files, conf.py, versions.html, and custom.css (default).",
    )
    mode_group.add_argument(
        "--post-build",
        metavar="HTML_DIR",
        type=Path,
        help="Verify built Sphinx HTML output in HTML_DIR.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    if args.post_build is not None:
        return run_post_build(args.post_build.resolve())
    return run_pre_build(repo_root)


if __name__ == "__main__":
    sys.exit(main())
