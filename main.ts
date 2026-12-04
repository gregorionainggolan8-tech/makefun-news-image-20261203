// news-image-20261203 — "Sum up 3 December's world news in one image".
//
// The entry is a newspaper-style front page for Thursday 3 December 2026:
// one hero story (the oil tanker that hit a mine in the Strait of Hormuz)
// plus four panels (the Kyiv mall strike, Jensen Huang's Senate testimony
// on smuggled Nvidia chips, Bitcoin's 12% slide to a two-year low, and the
// winter storm flooding Gaza's tents). The picture was drawn at build time
// by gen_image.py (Pillow primitives only, no photos, no network) and is
// shipped here as entry.png.
//
// This program only copies that finished image to the output directory
// as entry.png: no network, no randomness, no model calls, so two runs
// write byte-identical files.
import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));

// Local guardrail only: the gate refuses pictures over 1 MiB or over
// 1024x1024 pixels, so warn on stderr instead of failing silently.
const bytes = statSync(src).size;
if (bytes > 1048576) {
  console.error(`main.ts: entry.png is ${bytes} bytes, over the 1 MiB gate limit`);
}
