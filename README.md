# news-image-20261203 — The World in One Day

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

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Two runs write byte-identical files. Image: 1024×1024 PNG, under 1 MiB.
