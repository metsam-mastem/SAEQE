#!/usr/bin/env python3
"""Validate repository-local Markdown links, SVG XML, and JSON Schema contracts."""
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

from jsonschema import Draft202012Validator, ValidationError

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

schema_files = sorted((ROOT / "docs" / "03-architecture" / "schemas").glob("*.schema.json"))
for schema_path in schema_files:
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
    except (json.JSONDecodeError, OSError, Exception) as exc:
        errors.append(f"{schema_path.relative_to(ROOT)}: invalid JSON Schema: {exc}")

memory_schema_path = ROOT / "docs" / "03-architecture" / "schemas" / "memory-record-1.0.schema.json"
fixture_path = ROOT / "tests" / "fixtures" / "memory-record.valid.json"
if memory_schema_path.exists() and fixture_path.exists():
    try:
        memory_schema = json.loads(memory_schema_path.read_text(encoding="utf-8"))
        fixture = json.loads(fixture_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(memory_schema)
        validator.validate(fixture)
        negative_case = dict(fixture)
        negative_case["unexpected_property"] = "must be rejected"
        try:
            validator.validate(negative_case)
            errors.append("memory record schema: additionalProperties=false negative test unexpectedly passed")
        except ValidationError:
            pass
    except (json.JSONDecodeError, OSError, ValidationError) as exc:
        errors.append(f"memory record fixture validation failed: {exc}")
else:
    errors.append("memory record schema or valid fixture is missing")

print(
    f"Markdown files: {len(markdown_files)}; local links checked: {links_checked}; "
    f"SVG files parsed: {len(svg_files)}; JSON Schemas checked: {len(schema_files)}"
)
if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
print("Documentation, SVG, and JSON Schema checks passed.")
