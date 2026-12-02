#!/usr/bin/env python3
"""Validate the SAEQE engineering-standards library and package metadata example."""
from pathlib import Path
import json
import re
import sys

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
STD = ROOT / "docs" / "11-engineering-standards"
errors = []

def fail(message):
    errors.append(message)

def main():
    if not STD.is_dir():
        fail("engineering standards directory is missing")
    else:
        for path in sorted(STD.rglob("*")):
            if not path.is_file():
                continue
            if path.name == "README.md":
                continue
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*(?:\\.[a-z0-9]+)*", path.name):
                fail(f"{path.relative_to(ROOT)}: new standards filename must use lowercase kebab-case")
        ids = {}
        for path in sorted(STD.glob("*.md")):
            source = path.read_text(encoding="utf-8")
            match = re.search(r"^\\*\\*Document ID:\\*\\*\\s*(SAEQE-[A-Z0-9-]+)\\s*$", source, re.MULTILINE)
            if not match:
                fail(f"{path.relative_to(ROOT)}: missing controlled Document ID")
                continue
            doc_id = match.group(1)
            if doc_id in ids:
                fail(f"{path.relative_to(ROOT)}: duplicate Document ID {doc_id} also in {ids[doc_id]}")
            ids[doc_id] = str(path.relative_to(ROOT))

    schema_path = STD / "package-manifest.schema.json"
    example_path = STD / "package-manifest.example.json"
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        example = json.loads(example_path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        validator.validate(example)
        invalid = dict(example)
        invalid["unexpected"] = True
        if validator.is_valid(invalid):
            fail("package manifest schema must reject unknown fields")
        invalid_name = dict(example)
        invalid_name["name"] = "Bad Package Name"
        if validator.is_valid(invalid_name):
            fail("package manifest schema must reject invalid package names")
    except Exception as exc:
        fail(f"package manifest schema/example validation failed: {exc}")

    print(f"Engineering standards: {len(list(STD.glob('*.md')))} Markdown guides; {len(ids)} unique IDs")
    print("Package manifest schema and example checked")
    if errors:
        print("\\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("Engineering standards checks passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
