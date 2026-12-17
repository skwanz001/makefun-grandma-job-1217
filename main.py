"""One line that explains a modern job to Grandma.

The job here is cybersecurity, told through a picture Grandma already
owns: a night watchman, a bank, and visitors at the door. The twist is
that this bank has no building and its visitors have no faces, which is
exactly the strange part of guarding things that live on computers.
"""

import os

# Draft line: plain words only, no jargon, one sentence.
LINE = (
    "Grandma, I'm the night watchman for a bank with no building, "
    "turning away faceless visitors who try every door but never knock."
)


def check(line: str) -> None:
    # The brief caps the line at 25 words and the gate at 200 characters,
    # and it must stay a single sentence, so fail loudly if an edit
    # ever breaks any of those three limits.
    words = line.split()
    assert 1 <= len(words) <= 25, f"{len(words)} words, over the 25 cap"
    assert 1 <= len(line) <= 200, f"{len(line)} chars, over the 200 cap"
    assert line.endswith(".") and line.count(".") == 1, "not one sentence"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
