#!/usr/bin/env python3
"""Validate repository Markdown links, SVG XML and JSON Schema contracts."""
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
IGNORE = {".git", ".venv", "node_modules", "__pycache__"}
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

schema_dir = ROOT / "docs" / "03-architecture" / "schemas"
schema_files = sorted(schema_dir.glob("*.schema.json"))
for schema_path in schema_files:
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        errors.append(f"{schema_path.relative_to(ROOT)}: invalid JSON Schema: {exc}")

memory_schema_path = schema_dir / "memory-record-1.0.schema.json"
fixture_path = ROOT / "tests" / "fixtures" / "memory-record.valid.json"
if memory_schema_path.exists() and fixture_path.exists():
    try:
        schema = json.loads(memory_schema_path.read_text(encoding="utf-8"))
        fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        validator.validate(fixture)
        invalid = dict(fixture)
        invalid["unexpected_property"] = "must be rejected"
        if validator.is_valid(invalid):
            errors.append("memory record schema: unknown-property negative fixture unexpectedly passed")
        invalid_scope = dict(fixture)
        invalid_scope["scope"] = {"kind": "project"}
        if validator.is_valid(invalid_scope):
            errors.append("memory record schema: incomplete-scope negative fixture unexpectedly passed")
    except Exception as exc:
        errors.append(f"memory record fixture validation failed: {exc}")
else:
    errors.append("memory record schema or valid fixture is missing")

print(
    f"Markdown files: {len(markdown_files)}; local links checked: {links_checked}; "
    f"SVG files parsed: {len(svg_files)}; JSON Schemas checked: {len(schema_files)}"
)
if errors:
    print("\n".join(f"ERROR: {error}" for error in errors))
    sys.exit(1)
print("Documentation, SVG and JSON Schema checks passed.")
