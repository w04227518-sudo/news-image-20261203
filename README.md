# Thursday 3 December 2026 — the world in one image

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/w04227518-sudo/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/w04227518-sudo/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world news of Thursday 3 December 2026: 31 stories
across 13 regions, with 13 drawn scenes, a UTC timeline, the day in numbers,
a world map with pins, and a DATE CHECK box listing the near-misses that are
*not* 3 December news.

The day's three biggest stories: a Russian strike on a Kyiv shopping mall
kills 4; Kim Jong Un ends his China state visit and heads home; NASA's Europa
Clipper skims past Earth at 20:14 UTC.

## How it was made

`draw.py` draws the whole image from scratch with PIL (no network, no
photos): masthead, numbers strip, UTC timeline, 3 large pictured cards, 10
more pictured cards, an ALSO list of 18 more stories, a dotted world map, a
DATE CHECK box and a sources footer. `main.ts` copies the resulting
`entry.png` to the output directory. Every story was verified against a dated
source as having happened or been first reported on 3 December 2026; see
`verification.md`.

## Run it

```sh
python3 draw.py        # writes entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```
