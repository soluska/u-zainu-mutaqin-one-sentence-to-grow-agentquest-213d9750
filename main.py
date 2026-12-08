#!/usr/bin/env python3
"""Write one sentence with the best idea for growing AgentQuest.

The idea: split every badge into seven fragments, one minted per daily
check-in, so each check-in visibly finishes part of a badge and completing
one badge pulls the user straight into the next. It builds on AgentQuest's
existing badges and check-ins instead of replacing them.
"""

import os

SENTENCE = (
    "Split every badge into seven fragments, one minted per daily check-in, "
    "so each check-in visibly finishes part of a badge and completing one "
    "badge pulls you straight into the next."
)

MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(
            f"sentence must be 1-{MAX_CHARS} characters, got {len(SENTENCE)}"
        )
    if not SENTENCE.strip():
        raise ValueError("sentence must not be only whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
