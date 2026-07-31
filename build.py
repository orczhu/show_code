#!/usr/bin/env python3
"""Scan code/ directory and emit data.js for the static site."""
import json
from pathlib import Path

CODE_DIR = Path(__file__).parent / "code"

data = {}
for company_dir in sorted(CODE_DIR.iterdir()):
    if not company_dir.is_dir() or company_dir.name.startswith("."):
        continue

    entries = {}
    code_files = sorted(
        f for f in company_dir.iterdir()
        if f.is_file() and not f.name.startswith(".") and f.suffix != ".md"
    )

    for f in code_files:
        entry = {"code": f.read_text(encoding="utf-8")}
        desc_file = f.with_suffix(".md")
        if desc_file.exists():
            entry["desc"] = desc_file.read_text(encoding="utf-8")
        entries[f.name] = entry

    if entries:
        data[company_dir.name] = entries

out = Path(__file__).parent / "data.js"
out.write_text(f"window.SOLUTIONS = {json.dumps(data, indent=2, ensure_ascii=False)};", encoding="utf-8")

total = sum(len(v) for v in data.values())
print(f"Built data.js — {len(data)} companies, {total} files")
