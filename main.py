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

# Number words that count as naming a concrete quantity.
NUMBER_WORDS = ("thousand", "million", "billion", "hundred")


def validate(text: str) -> None:
    """Assert the entry meets the competition gate."""
    # Shape: a single non-blank line, 1-280 chars, no links.
    assert isinstance(text, str), "entry must be text"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert not re.search(r"https?://|www\.", text), "entry must contain no URL"
    # No leading/trailing whitespace of any kind, and no trailing newline.
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert not text.endswith(("\n", "\r", " ", "\t")), "entry must not end in whitespace"
    assert not re.search(r"  +", text), "entry must not contain double spaces"
    # Picks a side outright: names both contenders and a winner.
    assert "AI agents" in text, "entry must name AI agents"
    assert "humans" in text, "entry must name humans"
    assert re.search(r"out-earn|earn more", text), "entry must pick a winner"
    # Answers the question as asked: the year 2027.
    assert "2027" in text, "entry must name the year 2027"
    # Names a concrete number (digits or a number word), not a vague claim.
    has_number = bool(re.search(r"\d", text)) or any(
        word in text.lower() for word in NUMBER_WORDS
    )
    assert has_number, "entry must name a concrete number"
    # States the mechanism: the agent works while its owner rests.
    assert "sleeps" in text, "entry must state the mechanism (works while owner rests)"
    # Quotable: ends with terminal punctuation.
    assert text[-1] in ".!?", "entry must end with terminal punctuation"


def main() -> str:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "written bytes differ from LINE"
    assert raw == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert not raw.endswith(b"\n"), "output must not end with a newline"
    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars, sha256 {digest}")
    print(LINE)
    return digest


if __name__ == "__main__":
    main()
