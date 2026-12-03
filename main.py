#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes the alarm clock's one-line excuse for failing to wake its owner
to /output/entry.txt. Single line, at most 100 characters.
"""

import os

ENTRY = "I rang, but your cat sat on me and now I take orders from the cat."


def main() -> None:
    # Grader mounts /output; allow an override for local runs.
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = ENTRY.strip()
    assert "\n" not in entry, "entry must be a single line"
    assert entry == ENTRY, "entry must not gain or lose whitespace"
    assert 1 <= len(entry) <= 100, f"entry must be 1-100 chars, got {len(entry)}"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
