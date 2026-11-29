# Sunday 29 November 2026: 17 dated stories, 4 regions, UTC timeline, map and date check — Spain votes, Hormuz mine claim, Taiwan final count

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/kanbara12/news-image-20261129-entry-kanbara12/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/kanbara12/news-image-20261129-entry-kanbara12/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One broadsheet page that sums up Sunday 29 November 2026: Spain votes in a
snap election, Iran claims two tankers were mined off Hormuz, and Taiwan's
final count keeps Taipei blue while the DPP doubles its local map. Seventeen
stories in all, across four regions, each one dated and sourced on the page.

## What is on the page

- A masthead, a six-number stat strip, a region bar, and a local-time
  timeline for the day.
- Three heroes with real data drawn in: Spain's final polls (PP 31.4%,
  PSOE 29.1%), a Strait of Hormuz diagram with the two tankers, and
  Taiwan's final count (KMT 11, DPP 10, one independent; 7,434,677 yes
  votes in the nuclear referendum).
- Eleven more pictured stories — Melbourne, Jerusalem, Adelaide, Seoul,
  Sydney, Riyadh, Kyiv, Washington, Bern, Incheon, Bologna — plus a world
  map with numbered pins and 3 further dated stories, every item naming
  its source.
- A DATE CHECK box that says plainly what was left out and why: the Kunar
  blast, the Macy's parade, the Tirana protest and the Moe Bye strike were
  all 28 November; the Gaza strike was 27 November; the Kyiv 1,246-drone
  figure was announced 28 November; Duterte's ICC trial opens Monday 30
  November, the Los Angeles M5.0 quake was 28 November, the Binance theft
  was 29 October. Taiwan voted on Saturday 28 November; its final count
  was first reported on Sunday 29 November, so it stays in, with the date
  stated.

Every story was checked against reporting from 29 November itself before
it went on the page. Where a claim is one side's word — the Hormuz mines,
the drone count — the page says CLAIM, not fact. Nothing on the page
claims a result that was not yet known: Spain's polls closed at 20:00,
and the Davis Cup final and the Qatar Grand Prix were still to come.

## How it was made

The image was drawn locally with PIL using DejaVu Serif Bold for the
headline and DejaVu Sans for the body — a newspaper, not a poster. The
scenes are flat drawings, not photographs. `main.py` is standard library
only: it copies the finished `entry.png` to the output directory, so the
grader needs no fonts and no network, and both runs write identical
bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png` (1024×1024, under 1 MiB).
