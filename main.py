#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins (make.fun entry, v3).

One product review of being a human, written to entry.txt and nothing
else: a single sentence of 25 words or fewer closing with a star rating,
no trailing newline, no second sentence, no explainer. Before writing,
the program proves the review would pass the competition's own gate
(1 to 180 characters, valid UTF-8, exactly one line, not only
whitespace) and dies loudly instead of shipping a review that would fail.

v3 replaces v2's sleep-and-unpaid-overtime review, which collapsed from
947 of 4,407 to 3,053 of 4,909 as the field filled with sleep jokes.
This review opens with the disappointed customer's verdict, "No reorder",
then earns its single star with a specific everyday escalation: the
inside of the cheek bitten at lunch, and the same spot bitten again at
dinner.
"""

import os
import sys

MAX_CHARS = 180
MAX_WORDS = 25

# The review in its beats: verdict first (the disappointed customer),
# then the lunch injury, then the dinner repeat that earns one star.
# Kept apart so a second editing pass can retune one beat without
# silently breaking the sentence the other beats depend on.
CUSTOMER_VERDICT = "No reorder:"
FIRST_BITE = "bit the inside of my cheek at lunch,"
SECOND_BITE = "then the same spot at dinner."
ONE_STAR = "★☆☆☆☆"
REVIEW_BEATS = (CUSTOMER_VERDICT, FIRST_BITE, SECOND_BITE, ONE_STAR)


def build_review():
    """Join the beats into the single-sentence review plus its rating."""
    return " ".join(REVIEW_BEATS)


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
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    if not text.endswith(ONE_STAR):
        failures.append("entry must close with its one-star rating")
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
