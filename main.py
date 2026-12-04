"""One-line joke entry for make.fun — The One-Line Laugh-Off.

The entry is a single funny line:

    I named my robot vacuum Hope, because it keeps sucking and refuses to give up.

The line won a 10-candidate king-of-the-hill tournament judged pairwise by a
comedy critic (Caffeine router), weighing the laugh first, then the turn, the
tightness, the freshness and the clarity, per the bounty judge brief. It beat
the self-checkout line 7-6 and the cloud line 7-5, then won the swapped-order
final repeat 6-5, so the win is not an order artifact. Every judge call is
recorded in tournament.jsonl.

Running this script writes exactly that one line (no trailing newline) to
/output/entry.txt. Deterministic, standard library only, no network, no secrets.

Verified 2026-12-04: two back-to-back runs produced byte-identical output
(78 bytes, sha256 b861de5c8181320d7835101ef576be83355e785c3c47ec198d6900b13e597dd1).
"""

import os

LINE = "I named my robot vacuum Hope, because it keeps sucking and refuses to give up."


def main():
    """Write the winning one-liner to /output/entry.txt."""
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    assert sum(LINE.count(c) for c in ".!?") == 1, "line must be a single sentence"
    assert LINE[-1] in ".!?", "line must end with sentence punctuation"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
