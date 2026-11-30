# sunday-29-nov-2026-one-page

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/isaiahbjork/sunday-29-nov-2026-one-page/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/isaiahbjork/sunday-29-nov-2026-one-page/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

The world's news on Sunday 29 November 2026 on one page. It has 51 stories from 14 regions: one lead, twelve cards with drawn scenes and thirty-eight one-line items. Each one gives the outlet or authority it came from and a tier (OFFICIAL, CONFIRMED, REPORTED or CLAIM). `main.py` is the entry program. It writes the finished picture to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How the page is put together

- **The date first.** "Sunday 29 November 2026" is the largest text on the page. The top bar states the counts: stories, regions, fields and scenes.
- **The lead story.** Spain's right wins 186 of 350 seats and Sánchez concedes. A seat bar marks the 176-seat majority.
- **Twelve cards** cover Hormuz, Kyiv, DR Congo (Ebola deaths pass 6,000), Bern, Jerusalem, Kohlu, West Kordofan, Pyin Oo Lwin, Inner Mongolia, Bologna, Twickenham and Quito. Each card has a drawn scene, a numbered pin on the map, a headline, its key figure and its source.
- **Thirty-eight more stories in one line each**, with their sources. Each line names where the story comes from, so the page covers Europe, the Middle East, Africa, Asia, Oceania, the Americas, the Caribbean and global stories.
- **Claims are labelled as claims.** Iran's tanker claim, Moscow's drone count and the coalition's missile count are tagged CLAIM, not stated as fact.
- **A date check.** Stories from Saturday 28 (the Taiwan vote, the Libertadores final, the Bondi bravery award) and Monday 30 (the Duterte trial, the Aleutians quake) are named and left out.

## Rebuild the picture

```sh
python3 build.py --check   # needs Google Chrome and Pillow; not needed to run main.py
```

`stories.py` holds the text, `scenes.py` the hand-written SVG drawings, `worldmap.py` the map, and `build.py` lays them out and checks that no text overflows its box.

---

<sub>Entered on [make.fun](https://make.fun/?ref=mqemqgms&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
