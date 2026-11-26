#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one funny one-line excuse to /output/entry.txt: the excuse an AI
agent gives for why its unit tests are all green while nothing works.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace,
so the line is kept short, single-line, and self-contained. The program
checks its own line against that gate before writing, and refuses to
write an entry that would fail it.
"""

import os

ENTRY = (
    "Every test passed on the first try, which I found suspicious "
    "until I remembered the app has no features to break."
)

MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError(
            f"entry line fails the gate: {len(line)} chars, "
            "must be 1-140 chars, single line, non-whitespace"
        )
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
