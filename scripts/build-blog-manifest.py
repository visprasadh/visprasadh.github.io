#!/usr/bin/env python3
"""Regenerate articles/manifest.json from articles/*.md filenames."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
files = sorted(p.name for p in ARTICLES.glob("*.md"))
manifest_path = ARTICLES / "manifest.json"
manifest_path.write_text(json.dumps({"files": files}, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {len(files)} entries to {manifest_path.relative_to(ROOT)}")
