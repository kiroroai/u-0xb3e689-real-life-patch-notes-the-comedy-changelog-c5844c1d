#!/usr/bin/env python3
"""Real-Life Patch Notes entry: writes one deterministic patch-note line
to /output/entry.txt (1-160 chars, UTF-8, single line)."""

import os

ENTRY = (
    "v4.0.2: fixed a bug where legs fell asleep sitting cross-legged "
    "and woke up full of needles. Users can now stand without the floor "
    "briefly becoming lava."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)  # no trailing newline: gate counts file chars, 1-160


if __name__ == "__main__":
    main()
