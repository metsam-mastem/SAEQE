#!/usr/bin/env python3
"""Validate repository-local Markdown links and SVG XML using Python stdlib."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
IGNORE = {".git", ".venv", "node_modules"}
LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)]+)\)")

def ignored(path):
    return any(part in IGNORE for part in path.parts)

errors = []
links_checked = 0
markdown_files = [p for p in ROOT.rglob("*.md") if not ignored(p)]
svg_files = [p for p in ROOT.rglob("*.svg") if not ignored(p)]

for md in markdown_files:
    source = md.read_text(encoding="utf-8")
    for match in LINK.finditer(source):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        target = target.split()[0] if target else ""
        if not target or target.startswith(("https://", "http://", "mailto:", "tel:", "#")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        links_checked += 1
        resolved = (md.parent / target).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"{md.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not resolved.exists():
            errors.append(f"{md.relative_to(ROOT)}: missing local target: {target}")

for svg in svg_files:
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"{svg.relative_to(ROOT)}: invalid SVG/XML: {exc}")

print(f"Markdown files: {len(markdown_files)}; local links checked: {links_checked}; SVG files parsed: {len(svg_files)}")
if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
print("Documentation and SVG checks passed.")
