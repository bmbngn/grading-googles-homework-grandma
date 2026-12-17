#!/usr/bin/env python3
"""Explain the job to Grandma: grading Google's homework, closed bakeries.

Design notes, first pass. The obvious modern jobs (data analyst, cloud
engineer) invite the obvious metaphors (spreadsheets, other people's
computers) that thousands of entries will already have used. A search
quality rater is a real modern job almost nobody pictures, and it maps
onto an image Grandma owns completely: a teacher marking homework. The
joke then has a concrete, checkable failure she has lived herself,
being confidently directed to a bakery that closed years ago, dated
2019 so the staleness is measurable rather than vague. The sentence
must do three things at once under the brief: name the work plainly
(grading answers), keep the job recognisable after the laugh, and stay
one sentence of at most 25 words with no industry jargon at all. The
200-character gate is respected with room to spare.
"""

import sys

ENTRY = (
    "Grandma, I grade Google's answers like homework so it stops "
    "confidently sending people to bakeries that closed in 2019."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 200 UTF-8 characters; the brief is
    stricter: one sentence, at most 25 words, plain words, and the
    job still recognisable at the end. One sentence is enforced by
    allowing exactly one full stop, at the end. The homework image,
    Google, and the dated closed bakery are asserted present because
    they carry the explanation and the laugh; a revision without
    them would be a clever phrase hiding the job, which the brief
    says earns nothing.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"brief fail: {len(text.split())} words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("must be exactly one sentence")
    for token in ("Grandma", "grade Google's answers", "homework",
                  "closed in 2019"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
