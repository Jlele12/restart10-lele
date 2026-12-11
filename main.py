#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup (u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Restart required to update: 3 of 3 files changed, 0 of 3 saved, 1 unknown device still holding the meeting room hostage."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
