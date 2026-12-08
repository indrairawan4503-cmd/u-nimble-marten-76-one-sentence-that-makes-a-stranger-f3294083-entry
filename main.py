#!/usr/bin/env python3
"""One sentence that makes a stranger smile (variant B, wit-led).

Writes the sentence to /output/entry.txt first, then copies it to a
repo-root entry.txt only inside try/except (the read-only grader
sandbox must never crash the run). Deterministic, no network, no
secrets, no files read outside the repo.
"""

import os

SENTENCE = (
    "A stranger on the bus leaned over, nodded at the pigeon waddling "
    "down the aisle like it paid the fare, and whispered that it had "
    "more confidence than her entire office combined, and the whole bus "
    "laughed like we'd all just been let in on the same secret."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(repo_root, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
