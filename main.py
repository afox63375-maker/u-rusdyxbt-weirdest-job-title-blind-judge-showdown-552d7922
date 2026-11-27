"""Weirdest Job Title: Blind Judge Showdown.

Writes one original job title to /output/entry.txt.

The title: "Senior Apologizer, Billionaire Division"
A corporate-sounding senior role whose entire job is saying sorry on
behalf of people rich enough never to say it themselves.
"""

import os

TITLE = "Senior Apologizer, Billionaire Division"

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 60


def self_check(title):
    """Gate mirror: 1-60 UTF-8 chars, not whitespace-only, one title."""
    if not isinstance(title, str):
        raise TypeError("title must be a string")
    if not (1 <= len(title) <= MAX_CHARS):
        raise ValueError("title must be 1-%d characters, got %d"
                         % (MAX_CHARS, len(title)))
    if not title.strip():
        raise ValueError("title must not be only whitespace")
    if "\n" in title or "\r" in title:
        raise ValueError("title must be a single line")
    title.encode("utf-8")
    return True


def main():
    self_check(TITLE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TITLE)
    # Round-trip check: what the grader reads must be exactly the title.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TITLE:
        raise ValueError("round-trip mismatch: %r != %r" % (written, TITLE))
    self_check(written)
    print("wrote %d chars to %s" % (len(TITLE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
