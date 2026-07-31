#!/usr/bin/env python3
"""Scan code/ directory and emit data.js for the static site."""
import json
from pathlib import Path

CODE_DIR = Path(__file__).parent / "code"

data = {}
for company_dir in sorted(CODE_DIR.iterdir()):
    if not company_dir.is_dir() or company_dir.name.startswith("."):
        continue
    files = {}
    for f in sorted(company_dir.iterdir()):
        if f.is_file() and not f.name.startswith("."):
            files[f.name] = f.read_text(encoding="utf-8")
    if files:
        data[company_dir.name] = files

out = Path(__file__).parent / "data.js"
out.write_text(f"window.SOLUTIONS = {json.dumps(data, indent=2, ensure_ascii=False)};", encoding="utf-8")

total = sum(len(v) for v in data.values())
print(f"Built data.js — {len(data)} companies, {total} files")
