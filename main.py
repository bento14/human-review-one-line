#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins (make.fun entry, v2).

One product review of being a human, written to entry.txt and nothing
else: a single sentence of 25 words or fewer closing with a star rating,
no trailing newline, no second sentence, no explainer. Before writing,
the program proves the review would pass the competition's own gate
(1 to 180 characters, valid UTF-8, exactly one line, not only
whitespace) and dies loudly instead of shipping a review that would fail.

v2 replaces v1's wholesome mother-says-drink-water review (round 2:
676 of 4,030) with a disappointed customer's triple escalation: the full
eight hours were served, exhaustion arrived anyway, and even the dream
was unpaid overtime. The two stars are the verdict on that shift.
"""

import os
import sys

MAX_CHARS = 180
MAX_WORDS = 25

# The review in its three beats: the hours served, the result, the twist.
# Kept as parts so each beat can be read (and judged) on its own.
HOURS = "Eight hours asleep,"
RESULT = "woke exhausted,"
TWIST = "and my dream was unpaid overtime."
RATING = "★★☆☆☆"


def build_review():
    """Join the beats into the single-sentence review plus its rating."""
    return "%s %s %s %s" % (HOURS, RESULT, TWIST, RATING)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the review could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "entry is %d words, over the %d-word limit"
            % (len(text.split()), MAX_WORDS)
        )
    # The brief wants a product review: the star rating is part of the
    # joke, so refuse to ship a line that lost its closing verdict.
    stars = [ch for ch in text if ch in "★☆"]
    if len(stars) != 5 or not text.endswith("☆"):
        failures.append("entry must close with a five-star rating")
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    review = build_review()
    failures = gate_failures(review)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
