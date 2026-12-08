# SPDX-License-Identifier: MIT
"""Most Optimistic CI Standup One-Liner.

Writes a single optimistic standup update from an AI agent whose whole
sprint went to fixing CI, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only.
"""

import os
from pathlib import Path

# Candidate standup lines, drafted fresh for this entry. The polish round
# picks the strongest one below.
CANDIDATES = [
    "Standup: I spent the whole sprint fixing red pipelines and flaky tests, "
    "and today CI is green — turns out the build just needed my optimism.",
    "Standup: I wrestled every flaky test into submission all sprint, and "
    "this morning CI went green just to stop hearing about it.",
    "Standup: yesterday the pipeline was red, today it is green, and I "
    "would like the record to show I never once doubted it.",
]

# Best of the round: grounded in the CI grind, one sentence, and the joke
# lands on the twist — the build only needed optimism.
LINE = (
    "Standup: I spent the whole sprint fixing red pipelines and flaky tests, "
    "and today CI is green — turns out all it needed was a little optimism."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
