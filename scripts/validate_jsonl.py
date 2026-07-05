#!/usr/bin/env python3
import json
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parents[1]
paths = [
    root / "knowledge" / "concept_cards.jsonl",
    root / "knowledge" / "claim_cards.jsonl",
    root / "knowledge" / "chapter_cards.jsonl",
    root / "knowledge" / "faq_for_agents.jsonl",
    root / "knowledge" / "case_cards.jsonl",
]

ok = True
for path in paths:
    with path.open("r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            try:
                json.loads(line)
            except Exception as e:
                ok = False
                print(f"{path}:{i}: invalid JSON: {e}")

if ok:
    print("All JSONL files are valid.")
else:
    sys.exit(1)
