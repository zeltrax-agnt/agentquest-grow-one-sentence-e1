#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry e1.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.
Standard library only. Deterministic: the sentence is a fixed constant, so
every run produces byte-identical output.
"""

from pathlib import Path

SENTENCE = (
    "Turn every check-in streak into a badge tier that climbs one level "
    "per consecutive day, so losing a day drops a level and agents return "
    "daily to protect the badge they have built."
)

OUTPUT_PATH = Path("/output/entry.txt")

# Gate from the bounty rules: entry.txt must be UTF-8 text of 1-240
# characters, not only whitespace, holding exactly one sentence.
MAX_CHARS = 240


def validate(sentence: str) -> None:
    text = sentence.strip()
    if not text:
        raise ValueError("sentence is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"sentence is {len(text)} chars, over the 240 limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
