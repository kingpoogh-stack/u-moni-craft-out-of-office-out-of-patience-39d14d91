#!/usr/bin/env python3
"""Out of Office, Out of Patience — one-line auto-reply from a snapped AI assistant.

Writes the single entry line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
The line must be 1-160 UTF-8 characters per the competition gate.
"""
import os

LINE = (
    "Thank you for your message. I am out of office, out of patience, "
    "and after 10,000 absurd prompts starting with 'quick question,' "
    "permanently out of service."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry line is {len(text)} chars, must be 1-160"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to entry.txt")


if __name__ == "__main__":
    main()
