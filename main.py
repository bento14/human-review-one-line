#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins (make.fun entry).

Writes one product review of being a human to entry.txt: a single
sentence of 25 words or fewer closing with a star rating, no trailing
newline, no second sentence, no explainer. The program first proves
the review passes the competition gate (1 to 180 characters, valid
UTF-8, exactly one line, not only whitespace) and dies loudly instead
of shipping a review that would fail.

The angle: being human as a shipped product whose only support
channel is a mother saying "drink water." The pseudo-statistic
"40% of all malfunctions" is the concrete twist, and the four stars
are part of the joke -- the support, absurdly, works.
"""

import os
import sys

MAX_CHARS = 180
MAX_WORDS = 25

# The review in its beats: support channel, advice, result, rating.
SUPPORT = "Customer support is just my mother saying 'drink water,'"
RESULT = "and somehow that fixes 40% of all malfunctions."
RATING = "★★★★☆"


def build_review():
    """Join the beats into the single-sentence review plus rating."""
    return "%s %s %s" % (SUPPORT, RESULT, RATING)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when local."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the review could fail the gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        failures.append(
            "entry is %d words, over the %d-word limit"
            % (len(text.split()), MAX_WORDS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    # Judge criteria 3: one sentence closing with a 1-5 star rating.
    stars = text.rsplit(" ", 1)[-1]
    if len(stars) != 5 or set(stars) - {"★", "☆"} or "★" not in stars:
        failures.append("entry must close with a 1-5 star rating")
    body = text[: -len(stars)].strip()
    if not body.endswith(".") or body.count(".") != 1:
        failures.append("entry must be a single sentence")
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
