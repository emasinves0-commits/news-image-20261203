# The World in One Day — Thursday, 3 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/emasinves0-commits/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/emasinves0-commits/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One broadsheet front page that sums up the world news of Thursday,
3 December 2026: **43 dated stories across 11 regions**, drawn as a
single 1024×1024 PNG.

## The day on the page

- **Lead:** Warren Buffett, the Oracle of Omaha, dies at 96 — the
  $1.2 trillion Berkshire Hathaway empire he built from a $20 million
  textile mill, his roughly $160 billion stake, and the succession
  that handed the chief executive's chair to Greg Abel on 1 January
  2026 and the chairmanship to his son Howard in September.
- **Second lead:** Kim Jong Un takes the red carpet in Beijing — a
  20-hour armoured-train journey, a 21-gun salute, and the first North
  Korean state visit to China since Kim Il-sung's in 1982.
- **Third lead:** Russian drones kill eight in Kyiv and damage
  embassies, part of a nationwide night of strikes.
- Below the leads: a numbers band (44 years since the last North
  Korean state visit, 224 dead off Mauritania, 20,000 flooded Gaza
  tents, a 363–166 Lok Sabha vote, 7.7 million US job openings), ten
  more front-page stories, thirty one-line briefs, a world map pinning
  every story, and a DATE CHECK box that reconciles the day's
  contested figures — Kyiv's toll across three wires, the rival drone
  counts, and the Mauritania death toll as it rose from 50 to 224.

Every figure on the page is attributed to its wire and carries a
confidence label (OFFICIAL, CONFIRMED, or REPORTED). Claimed figures
that could not be verified are flagged as claims and kept out of the
numbers band.

## How it is built

The poster is generated deterministically by a Python/PIL layout
engine from a structured stories file: masthead, region strip,
three illustrated leads, a numbers band, the day's top ten, one-line
briefs, a pin map, and the date-check box. Two renders of the same
input are byte-identical.

`main.ts` copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR`,
so the graded program writes exactly the image in this repository.

## License

MIT — see `LICENSE`.
