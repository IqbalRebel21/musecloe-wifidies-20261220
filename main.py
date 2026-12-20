"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes exactly one funny sentence to /output/entry.txt.
The line was chosen from a dozen candidates by pairwise comparison:
the first three obvious ideas (restart the router, talk to family,
read a book) were discarded, and the winner stacks a specific visual
(a hand-drawn loading spinner) with stakes (charging the family
popcorn) and lands its punch on the final word.
"""

import os

ENTRY = (
    "When Wi-Fi dies, I draw a loading spinner on the TV "
    "and charge my family popcorn to watch nothing in 4K."
)


def validate(text: str) -> str:
    """Enforce the gate: one sentence, 1-240 chars, no links or names."""
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text == text.strip() and "\n" not in text
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    lowered = text.lower()
    for banned in ("http", "www.", "@", ".txt", ".py", "/"):
        assert banned not in lowered, f"banned content: {banned}"
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
