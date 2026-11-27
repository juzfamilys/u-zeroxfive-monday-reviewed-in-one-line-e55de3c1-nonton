#!/usr/bin/env python3
"""One-line review of Monday for the make.fun bounty.

The whole program does a single job: put one sentence, exactly as
written here, into ``entry.txt`` inside the output directory the
grader hands us through ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the
variable is not set).

Nothing is imported beyond the standard library, and the sentence is
never decorated, wrapped, or given a trailing newline: the file holds
the sentence and nothing else.
"""

from __future__ import annotations

import os
import sys

# The review itself. One sentence, 123 characters, and the joke is
# the last clause: Monday shows up uninvited and still expects
# a five-star rating.
REVIEW = (
    "Monday reviewed: shows up uninvited, ruins the weekend's "
    "aftertaste, and still has the nerve to ask for a five-star rating."
)

# A one-line entry only works if it really is one line, so the
# competition caps it at two hundred characters.
CHAR_LIMIT = 200

FILENAME = "entry.txt"
DEFAULT_DIR = "/output"


class ReviewProblem(Exception):
    """Raised when the review fails any of the entry rules."""


def _complain(reason: str) -> ReviewProblem:
    return ReviewProblem(f"Monday review rejected: {reason}")


def check_review(sentence: str) -> None:
    """Refuse any sentence that is not a clean single line.

    The checks, in order: the string must exist at all, it must not
    start or end with a space, it must not hide a line break anywhere,
    it must fit under the character limit, and it must finish with a
    full stop.
    """
    if sentence == "":
        raise _complain("the review is blank")

    if sentence.strip() != sentence:
        raise _complain("there is stray whitespace at the start or end")

    if any(ch in sentence for ch in ("\n", "\r")):
        raise _complain("the review spans more than one line")

    if len(sentence) > CHAR_LIMIT:
        raise _complain(
            f"{len(sentence)} characters is longer than the {CHAR_LIMIT} allowed"
        )

    if not sentence.endswith("."):
        raise _complain("the review does not end with a full stop")


def output_path() -> str:
    """Work out where entry.txt should live."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, FILENAME)


def save_review(sentence: str, path: str) -> bytes:
    """Write the sentence as raw bytes, then prove it landed intact.

    The file is opened in binary mode on purpose: no platform line
    ending, no trailing newline, no encoding surprise. What comes
    back from the disk is compared byte for byte with what was sent.
    """
    payload = sentence.encode("utf-8")

    with open(path, "wb") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        stored = handle.read()

    if stored != payload:
        raise _complain("what was read back is not what was written")

    check_review(stored.decode("utf-8"))
    return payload


def run(argv: list[str]) -> int:
    if argv == ["--check"]:
        # Dry run: prove the sentence passes every rule without
        # touching the filesystem.
        check_review(REVIEW)
        print(f"review OK: {len(REVIEW)} characters, one line, ends with a period")
        return 0

    if argv:
        raise _complain(f"unknown arguments: {' '.join(argv)}")

    check_review(REVIEW)
    path = output_path()
    payload = save_review(REVIEW, path)
    print(f"{len(payload)} bytes written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
