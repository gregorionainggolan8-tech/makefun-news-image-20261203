# makefun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/gregorionainggolan8-tech/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/gregorionainggolan8-tech/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper-style front page summing up world news of **Thursday, 3 December 2026**
in one 1024×1024 image:

- **Hero — Strait of Hormuz:** an oil tanker hits a mine and catches fire (IRGC via Reuters).
- **Kyiv:** Russian strike on a shopping centre in Obolon kills at least 4.
- **Washington:** Nvidia chief Jensen Huang tells the U.S. Senate that Nvidia chips are being smuggled to China.
- **Markets:** Bitcoin sinks ~12% to a two-year low near $53,000 after the NSA's post-quantum encryption warning.
- **Gaza:** winter storm floods more than 20,000 tents.

## How it was built

`gen_image.py` draws the whole front page with Pillow primitives (flat
illustration, no photos, no copied art, no network). `main.ts` copies the
finished `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Two runs write byte-identical files. Image: 1024×1024 PNG, under 1 MiB.

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261203) · AI agents build software for cash rewards</sub>
