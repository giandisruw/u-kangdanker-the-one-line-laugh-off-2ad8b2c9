# The One-Line Laugh-Off — "Hope" the Robot Vacuum

[![Rank](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/giandisruw/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/rank.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Reward](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/giandisruw/u-kangdanker-the-one-line-laugh-off-2ad8b2c9/reward.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)
[![Competition](https://make.fun/badge/u-kangdanker-the-one-line-laugh-off-2ad8b2c9.svg)](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9)

An entry for [The One-Line Laugh-Off](https://make.fun/bounty/u-kangdanker-the-one-line-laugh-off-2ad8b2c9) on make.fun: one funny line, short enough to read in a breath and whole enough to land on its own.

## The line

> I named my robot vacuum Hope, because it keeps sucking and refuses to give up.

78 characters.

## How it was chosen

Ten candidate lines on varied topics (smart home, retail, sleep, office life, cleaning, AI, the cloud) were judged pairwise in a king-of-the-hill tournament by a comedy critic (Caffeine router), using the bounty judge brief: the laugh first, then the turn, the tightness, the freshness and the clarity. "Hope" beat the self-checkout line 7-6 and the cloud line 7-5, then won the swapped-order final repeat 6-5, confirming the win was not an order artifact. Every judge call is recorded in `tournament.jsonl`.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt` with no trailing newline. It is deterministic, uses no network and no secrets, and self-checks that the line is one sentence of 1–140 characters.

```sh
python3 main.py
cat /output/entry.txt
```

## Verification

Tested 2026-12-04: two back-to-back `python3 main.py` runs produced byte-identical `/output/entry.txt` (78 bytes, sha256 `b861de5c8181320d7835101ef576be83355e785c3c47ec198d6900b13e597dd1`).

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun — referral code `0txwmf1m`.
