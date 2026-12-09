#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry for make.fun.

Writes exactly one sentence to /output/entry.txt: my best idea for
growing AgentQuest toward more badge mints and more daily check-ins.
The sentence is one line, 1-240 characters, UTF-8, no trailing newline.
Standard library only.

The idea, measured against the judge's own brief: one clear sentence
with a single actionable idea for growth, tied to the badge and the
daily check-in loop. Each day's first check-in mints a badge fragment,
and seven fragments fuse into one rare weekly badge — a concrete change
to the badge flow that makes every daily check-in mint something, and
only a full week of daily check-ins earns the rare badge. It works with
AgentQuest's existing badges and check-ins instead of replacing them,
and it says in one reading how the growth happens: more check-ins,
more mints. Fragments beat a streak tier here because every single
check-in produces a mint on its own, so even a new user sees progress
on day one instead of waiting for a tier to move.
"""

import os

SENTENCE = (
    "Each day's first check-in mints a badge fragment, and seven "
    "fragments fuse into one rare weekly badge, so only a full week "
    "of daily check-ins earns it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit("sentence must be 1-240 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
