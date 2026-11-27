#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes one line, in the office printer's own voice, to /output/entry.txt.
Deterministic, stdlib-only, no input, no network.
"""

import os

LINE = (
    "PAPER JAM in Tray 2. I have fed 41,209 sheets through myself for this "
    "office and received zero thank-yous. Stop hitting me. "
    "I am a printer, not a piñata."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 240, f"line is {len(text)} chars, must be 1-240"
    assert text and not text.isspace()
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Verify the written file round-trips byte-identical before exiting.
    with open(os.path.join(output_dir, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == text + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
