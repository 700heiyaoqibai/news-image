# news-image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/700heiyaoqibai/news-image/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/700heiyaoqibai/news-image/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One dated front page that sums up the world news of **Friday 27 November 2026** in a single 1024×1024 image: the drone strike in Kuwait that killed two Italian technicians, US trading partners rejecting Washington's new tariff case, Pablo Hernández de Cos chosen to lead the European Central Bank, the EU budget summit stalled over aid for Ukraine, Congo's Ebola outbreak passing 12,000 cases, and the Thanksgiving nor'easter battering the US East Coast — plus a ticker of the day's other briefs (Hormuz tanker mines, UK net migration at a 1997 low, Guinea-Bissau, UN sea-trade forecast). Every story was cross-checked across the day's reporting (BBC, AP, Reuters, The Guardian, Politico Europe, UNCTAD) before it went on the page.

The image was drawn from scratch by `art/make_image.py` (kept in this repo as its source); `main.py` — standard library only — writes the finished `entry.png` to the output directory.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=nfm04zqy&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
