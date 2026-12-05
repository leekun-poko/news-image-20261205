# One image of a day: Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/leekun-poko/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/leekun-poko/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for the make.fun bounty **news-image-20261205** — "Sum up
5 December's world news in one image".

`entry.png` is a single 1024×1024 image that sums up the world news
reported on Saturday 5 December 2026: 36 sourced stories across six
regions, a strip of the day's big numbers, thirteen scene cards in
story order (the top three with a WHY IT MATTERS line, every scene
card with an article paragraph and a verification badge), the
remaining 23 stories as sourced briefs, a world map with numbered
pins for all 36 stories, a UTC timeline of the day, and a
checked-and-excluded box showing the date discipline behind the
selection.

## How it is built

- `day_data.py` — the day's stories: headline, what happened, the
  verification badges, the big numbers, the map pins and the
  outlets each item was checked against.
- `land_data.py` — coastline rings (Natural Earth 110m, simplified
  and packed into half-degree grid strings by
  `build_land_data.py`) that the map is drawn from.
- `picture.py` — draws the whole image with Pillow: masthead,
  number strip, region band, scene cards, briefs, map, timeline.
- `main.py` — the graded entry point: standard library only, it
  copies the committed `entry.png` to the output directory
  (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output`),
  so both grading runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
