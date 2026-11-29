# Ballots in Madrid, Bombs in Myanmar — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/yandreload/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/yandreload/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
($100 USDC, 50 paid places, closes Tue 1 Dec 2026 07:00 WIB).

## The image

A 1024×1024 newspaper front page, "THE WORLD IN ONE DAY", summing up
Sunday 29 November 2026 in a lead story, six supporting stories,
a "day in numbers" band and an "also today" ticker:

- **Lead — Madrid, Spain:** Spain votes in a snap general election.
  Polls open 09:00–20:00 CET as 38.7 million Spaniards choose 350
  Congress seats. Polls favour the conservative People's Party; a
  government with the far right would be a first since Franco.
- **Myanmar:** three days of military airstrikes killed about 60
  people, including 21 at a wedding in Moe Bye, five of them children.
- **Ukraine war:** Russian drone attacks killed at least 10 civilians
  overnight, seven of them in Nizhyn.
- **Gaza:** Hamas says an Israeli strike in Gaza City targeted its
  leader Izz al-Din al-Hayya. He and his family survived, the group says.
- **California:** a magnitude 5.0 quake struck off Manhattan Beach;
  tremors were felt across Los Angeles. No major damage was reported.
- **Riyadh:** Saudi air defences intercepted missiles as the Houthis
  claimed attacks on Riyadh airport and energy sites.
- **London:** the UK Pensions Department confirmed a deliberate
  cyberattack caused an outage; payments continued, officials said.
- **Also today:** Costa Rica bars UN rapporteur Albanese; Spain into
  the Davis Cup final; Gukesh–Sindarov drawn 2–2 in game 4; Iran claims
  it downed a drone over Hormuz; Netanyahu offers Eisenkot first turn
  as PM.

Every story is dated on the image or in [SOURCES.md](SOURCES.md).

## How it is built

- `generate.py` — the build tool (Python 3 + Pillow). It draws the
  whole front page from the fixed story text in the file and writes
  `entry.png`. Run it to rebuild the image.
- `entry.png` — the committed entry image, 1024×1024, under 1 MiB.
- `main.py` — the entrypoint (Python 3.13, standard library only). It
  copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `/output`), so the
  judge sees exactly the committed bytes. Deterministic: run it twice,
  get the same file.
