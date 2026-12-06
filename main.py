#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line to /output/entry.txt picking a side outright: AI agents
earn more than humans by 2027. The mechanism is concrete — one agent
closes a thousand deals while its owner sleeps — and the turn of phrase
is the point: a salary was always just rent on a body that needs rest.

Stdlib only. Deterministic: the same bytes on every run.
"""

import hashlib
import os
import re

LINE = (
    "By 2027 AI agents out-earn humans: one agent closes a thousand "
    "deals while its owner sleeps, because a salary was always just "
    "rent on a body that needs rest."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Assert the entry meets the competition gate."""
    assert isinstance(text, str), "entry must be text"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert not re.search(r"https?://|www\.", text), "entry must contain no URL"
    assert text == text.strip(), "entry must not have leading/trailing space"


def main() -> str:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "written bytes differ from LINE"
    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, sha256 {digest}")
    print(LINE)
    return digest


if __name__ == "__main__":
    main()
