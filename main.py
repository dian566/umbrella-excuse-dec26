#!/usr/bin/env python3
"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

A make.fun entry: the excuse the umbrella itself would give if it
could talk. The premise is shameless employment logic — the gust
did not break it, the gust offered it severance, and flipping was
the first raise it ever got.
"""

import os

ENTRY = (
    "That gust didn't break me, it offered severance: after a "
    "hundred unpaid drizzles, flipping two blocks from your "
    "9 a.m. meeting was my first raise."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the one sentence, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the sentence would break the gate or brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    # The brief, checked piece by piece: the umbrella speaks for
    # itself, the premise is severance rather than breakage, the
    # detail is specific (the gust, the hundred drizzles, the
    # 9 a.m. meeting two blocks away), and the punchline is the
    # raise. One sentence only — the only full stops allowed are
    # the ones inside "9 a.m." and the final one.
    required = {
        "the gust": "That gust didn't break me",
        "the premise": "it offered severance",
        "the grievance": "a hundred unpaid drizzles",
        "the meeting": "two blocks from your 9 a.m. meeting",
        "the punchline": "was my first raise.",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))
    without_abbrev = text.replace("9 a.m.", "9 am")
    if without_abbrev.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in text for mark in ("!", "?", "(", ")", "[", "]", "*")):
        raise ValueError("no exclamations, questions or asides allowed")
    if "  " in text or text != text.strip():
        raise ValueError("entry must have single spacing and no padding")
    # Order matters for the laugh: denial first, severance second,
    # the raise last, so the punchline lands at the full stop.
    if text.index("severance") > text.index("first raise"):
        raise ValueError("the premise must come before the punchline")


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single sentence,
    # still inside the 200-character gate after the round trip.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated sentence")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
