[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/itzalisha99/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/itzalisha99/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Day — Friday 4 December 2026

One image that sums up Friday 4 December 2026 in world news, built for
make.fun's "Sum up 4 December's world news in one image" bounty.

## What it shows

10 stories, every one verified from live sources as a 4 December 2026
story, across 4 regions:

- **Kyiv mourns** — a Day of Mourning for 13 people killed in Russian
  strikes on Dec 2–3 (Kyiv Independent)
- **Gaza storm** — winter rain floods 22,500 tents; Nasser Hospital wards
  shut (Arab News)
- **Hasan: court decides** — the US Supreme Court weighs a last appeal;
  firing-squad execution set for Sat Dec 5 (USA Today)
- **Chess: Game 9** — Sindarov leads champion Gukesh 5–3 in Geneva
  (Chess.com)
- **Ladakh votes** — first polls for all 8 hill councils: 95 seats, 266
  candidates (PTI)
- **RBI decides today** — India's rate decision at 10:00 IST
  (Business Standard)
- Plus: India weather (IMD), Flipkart's CEO last day, the US jobs report,
  and Bologna v Roma in Serie A.

The image also carries a UTC timeline of the day, a world map with numbered
dots matching the stories, and a DATE CHECK box naming the big stories we
deliberately left out because they happened on Dec 1–3, not Dec 4.

The picture is drawn by hand in code (PIL) — no photos, no copied images.

## How to run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is standard library only: it copies `entry.png` into the output
directory after checking the PNG signature, size, dimensions, every chunk
CRC, and the IEND marker, then reads the written file back and confirms its
SHA-256 matches. Both runs write the same bytes.

## Files

- `entry.png` — the finished 1024×1024 image (133,362 bytes)
- `main.py` — the entrypoint (stdlib only)
- `draw_entry.py` — the script that painted `entry.png`
- `README.md`, `LICENSE`
