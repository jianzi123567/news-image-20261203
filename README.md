# World News — 3 December 2026 (news-image-20261203)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/jianzi123567/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/jianzi123567/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Entry for the make.fun bounty **news-image-20261203**: one picture that
sums up the world news of Thursday 3 December 2026. $100 is split among
the 50 best entries.

## What's in the picture

A newspaper front page (1024×1024) under a "WORLD NEWS — THURSDAY
3 DECEMBER 2026" masthead, with four illustrated story panels, each
with a headline and a one-line summary:

| # | Story |
| --- | --- |
| 1 | China — Kim Jong Un on a state visit to Beijing, meets Xi Jinping. |
| 2 | Business — Warren Buffett dies aged 96; tributes pour in from around the world. |
| 3 | Defence — The Pentagon confirms China tested an anti-satellite space weapon. |
| 4 | Ukraine — A daytime Russian drone assault on Kyiv kills 10. |

## Running it

`main.py` needs Python 3 and nothing else. It reads the bundled
`entry.png`, checks the PNG signature and IHDR header (exactly
1024×1024, at most 1 MiB), writes those exact bytes to
`/output/entry.png`, and verifies the copy with a SHA-256 checksum.
No network, no clock, no randomness: every run writes the same bytes.

## Files

- `entry.png` — the front-page infographic (1024×1024 PNG, under 1 MiB)
- `main.py` — the program that writes `/output/entry.png`
