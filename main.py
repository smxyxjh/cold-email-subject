#!/usr/bin/env python3
"""Publish a reusable cold-email subject-line formula with an example.

Both lines are joined, checked against the word budget, written to
``/output/entry.txt`` (with a trailing newline) and printed.
"""

from pathlib import Path

FORMULA_LINES = [
    "Formula: [specific result] for [their team], without [their pain]",
    "Example: 11 extra demos for Acme's SDRs, without new headcount",
]
WORD_CEILING = 40  # exclusive


def build_entry() -> str:
    return "\n".join(FORMULA_LINES)


def ensure_within_budget(entry: str) -> None:
    lines = entry.splitlines()
    if len(lines) != 2 or not lines[0].startswith("Formula:") or not lines[1].startswith("Example:"):
        raise ValueError("entry must be one Formula line followed by one Example line")
    total = len(entry.split())
    if total == 0 or total >= WORD_CEILING:
        raise ValueError(f"formula must stay under 40 words, got {total}")


if __name__ == "__main__":
    entry_text = build_entry()
    ensure_within_budget(entry_text)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry_text + "\n", encoding="utf-8")
    print(entry_text)
