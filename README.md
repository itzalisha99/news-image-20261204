[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/itzalisha99/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/itzalisha99/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday 4 December 2026

One image that sums up Friday 4 December 2026 in world news, built for
make.fun's "Sum up 4 December's world news in one image" bounty.

## What it shows

50 stories, every one verified from live sources as a 4 December 2026
story, across 7 regions — with a UTC timeline, a world map with numbered
dots matching the stories, a source beside every story, and a DATE CHECK
box naming the big stories deliberately left out because they happened on
Dec 1–3, not Dec 4.

Featured six:
- **Kyiv hit again** — fresh Russian strikes kill 8 (Moneycontrol)
- **Gaza storm** — winter rain floods 22,500 tents, second day (Arab News)
- **RBI announces its decision** — Governor Malhotra delivers the 10:00 IST
  statement; inflation hit 6.09% in October (Business Standard)
- **Bitcoin near two-year low** — after Thursday's ~12% plunge (Bloomberg)
- **Carney drops Canada's 2030 climate target** (BBC)
- **Chess Game 9** — Sindarov leads champion Gukesh 5–3 (Chess.com)

Plus 44 more across Europe, North America, the Middle East, South Asia,
East Asia & Pacific, Africa and South America — Kyiv's Day of Mourning,
Prince Harry's security case, the US jobs report, Trump's 63 pardons,
the Hormuz standoff, Ladakh's first hill-council polls, the Sama-Sama
naval drill, Google's Soweto centre, and Brazil's Dosimetry Law trial.

The picture is drawn by hand in code (PIL) — no photos, no copied images.

## How to run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is standard library only: it copies `entry.png` into the output
directory after checking the PNG signature, size, dimensions, every chunk
CRC, and the IEND marker, then reads the written file back, re-validates
it, and confirms its SHA-256 matches. Both runs write the same bytes.

## Files

- `entry.png` — the finished 1024×1024 image
- `main.py` — the entrypoint (stdlib only)
- `draw_entry.py` — the script that painted `entry.png`
- `README.md`, `LICENSE`
