# The World in One Image — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Trellisy/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Trellisy/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world news of Friday 4 December 2026 — 39 stories
across 11 regions, 13 drawn scene cards, a world map with numbered pins, a
UTC timeline, a numbers strip and 26 more one-line stories, plus a HOW SURE
legend and a DATE CHECK bar naming the 3 December stories left out (Jensen
Huang's Senate hearing, Trump signing the permitting overhaul, the Kyiv mall
strike, the Manchester arena evacuation, the record billionaire count).

Lead stories: Kyiv's day of mourning for 13 killed; India's 50bp rate hike
to 6.00%; more tankers hit by sea mines off Oman; Kim Jong Un home at dawn
by train after his first China state visit; at least 62 killed in the Papua
riots; Yoon Suk Yeol's sentence cut to 23 years; Italy's 24-hour general
strike; Sydney's 39–41°C heatwave and total fire ban; 500 international
troops to deploy to Gaza within two months; John Bolton sentenced in
Maryland; Sara Duterte takes the stand in her impeachment trial; Gambia's
silent day before its presidential vote; and the Paris shadow-fleet talks
with 40 countries. Sources: Reuters, Al Jazeera, Yonhap, AFP, Hindu
BusinessLine, Kyiv Independent, Straits Times, Africa Press.

The image was drawn in code (Python + PIL, no network, no fetched fonts)
from a verified story list; every story carries a region, a topic, a status
badge (DONE / SAID / REPORTED), a headline, a summary, a why-it-matters
line, a source and a UTC time. Coverage window: events that happened or
were first reported on 4 December 2026.

Entered on [make.fun](https://make.fun/bounty/news-image-20261204) as
@trellisy.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network) copies `entry.png`
(1024×1024 PNG) to `/output/entry.png`, byte-identical on every run.
