#!/usr/bin/env python3
"""Generate a WiX v4 Fragment (.wxs) for all built Sphinx HTML files."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import posixpath
import uuid
import xml.etree.ElementTree as ET

WIX_NS = "http://wixtoolset.org/schemas/v4/wxs"
NAMESPACE_UUID = uuid.UUID("7A3E9B2D-4F1C-4E8A-B6D0-9C2E5F1A8B43")


def make_id(prefix: str, rel_path: str) -> str:
    digest = uuid.uuid5(NAMESPACE_UUID, rel_path).hex[:20]
    return f"{prefix}_{digest}"


def build_wxs(html_dir: Path, out_wxs: Path) -> int:
    if not html_dir.is_dir():
        raise FileNotFoundError(f"HTML directory not found: {html_dir}")

    ET.register_namespace("", WIX_NS)
    wix = ET.Element(f"{{{WIX_NS}}}Wix")
    fragment = ET.SubElement(wix, f"{{{WIX_NS}}}Fragment")
    comp_group = ET.SubElement(fragment, f"{{{WIX_NS}}}ComponentGroup", {"Id": "HtmlDocsComponents"})

    dir_ref = ET.SubElement(fragment, f"{{{WIX_NS}}}DirectoryRef", {"Id": "HtmlDocsFolder"})
    dir_elements: dict[str, ET.Element] = {"": dir_ref}

    def ensure_dir(rel_dir: str) -> str:
        if rel_dir in dir_elements:
            return "HtmlDocsFolder" if rel_dir == "" else make_id("Dir", rel_dir)
        parent = posixpath.dirname(rel_dir)
        ensure_dir(parent)
        dir_id = make_id("Dir", rel_dir)
        dir_el = ET.SubElement(
            dir_elements[parent],
            f"{{{WIX_NS}}}Directory",
            {"Id": dir_id, "Name": posixpath.basename(rel_dir)},
        )
        dir_elements[rel_dir] = dir_el
        return dir_id

    count = 0
    for root, dirs, files in os.walk(html_dir):
        dirs.sort()
        for fname in sorted(files):
            full_path = Path(root) / fname
            rel_path = full_path.relative_to(html_dir).as_posix()
            rel_dir = posixpath.dirname(rel_path)
            dir_id = ensure_dir(rel_dir)
            comp_id = make_id("Comp", rel_path)
            file_id = make_id("File", rel_path)
            guid = str(uuid.uuid5(NAMESPACE_UUID, f"comp:{rel_path}")).upper()
            comp = ET.SubElement(
                comp_group,
                f"{{{WIX_NS}}}Component",
                {"Id": comp_id, "Directory": dir_id, "Guid": guid},
            )
            ET.SubElement(
                comp,
                f"{{{WIX_NS}}}File",
                {"Id": file_id, "Source": str(full_path), "KeyPath": "yes"},
            )
            count += 1

    out_wxs.parent.mkdir(parents=True, exist_ok=True)
    tree = ET.ElementTree(wix)
    ET.indent(tree, space="  ")
    tree.write(out_wxs, encoding="utf-8", xml_declaration=True)
    print(f"Generated {out_wxs} with {count} files.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--html-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    return build_wxs(args.html_dir.resolve(), args.out.resolve())


if __name__ == "__main__":
    raise SystemExit(main())
