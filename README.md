# news-image-20261128 — The World in One Day (SLIM edition)

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Zoldix/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Zoldix/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One newspaper front page for **Saturday 28 November 2026** (UTC): the
day's 15 main stories from 6 regions in a single 1024×1024 image, set
in large type so the page reads at a glance — and at thumbnail size.
This repository is the entry for the make.fun competition
`news-image-20261128`. (Slim edition: only the main stories, following
the format that replaced the dense 33-story layout of the previous
round.)

## What is in the picture

`entry.png` is a 1024×1024 PNG. The three lead panels carry AI-generated
flat-vector illustrations made for this entry (Taipei 101 with a ballot
box over a map of Taiwan; an offshore oil platform with a judge's
gavel over the sea; a domed parliament with a ballot box and voters);
each one passed a guess-the-scene check with no text inside the image.
Every other element is drawn from Pillow primitives. The masthead is
the date itself, and the news cutoff is fixed at
**28 Nov 2026 · 23:59 UTC**.

- **Top story:** DPP doubles seats in Taiwan vote — the DPP wins 10 of
  22 mayoral seats, up from 5, while the KMT keeps Taipei.
  (Reuters; REPORTED)
- **Second story:** Court rejects Falklands oil bid — the Law of the
  Sea tribunal votes 18–3 against Argentina's bid to stop the Sea
  Lion project, so drilling goes ahead. (Reuters; CONFIRMED)
- **Third story:** Coalition ousts Labor in Victoria — the
  Liberal-National coalition wins 49 of 88 seats, ending 12 years of
  Labor rule. (Reuters; CONFIRMED)
- **Twelve main cards:** Russia says 1,246 drones downed · Tear gas in
  Tirana protests · Russell takes Qatar pole · MSF condemns Gaza
  strike · Houthis: strikes hit Sanaa · Macy's 100th parade marches ·
  Black Friday sales hit $13.1B · 5.0 quake shakes Los Angeles ·
  Canary boat toll rises to 14 · School blast kills 7 in Kunar ·
  191,000 still without power · Honduras bus crash kills 9. The
  cards use the slim prototype's
  card template (region-colour top band, circular number badge,
  source pill and region name in the bottom row); every card also
  carries a small flat-vector illustration on its right side — a
  symbolic scene drawn with Pillow primitives (a drone, a protest
  crowd with a flag, an F1 car under a chequered flag, a clinic tent
  with a red cross, explosion smoke over a city, a parade balloon,
  a shopping bag with a rising chart, shaking towers, a rescue boat,
  a school with blast smoke, a dark house under lightning, a yellow
  bus on a winding mountain road) — never a portrait of a real
  person.
- A six-event UTC timeline, a pin map of the 15 stories — drawn at a
  uniform scale from Natural Earth coastline data, so the continents
  keep their true proportions — and a DATE CHECK panel that sets
  aside eight 27 November stories which are not 28 November news.
  Every map pin sits at the true longitude/latitude of its story
  (Taipei, the Falklands, Melbourne, Kyiv, Tirana, Lusail, Gaza,
  Sanaa, New York, Washington DC, Los Angeles, El Hierro, Asadabad,
  Missouri, Comayagua), with nudges of at most 8 px used only to
  separate pins in the US and Europe/Middle East clusters. The last
  card row holds three cards, so the card grid is full with no
  empty cell.
- No Africa card this round: no Africa story dated 28 November 2026
  could be verified from two major outlets (the CAS ruling on
  Senegal's AFCON title was 24 November; Uganda's Lubero withdrawal
  was announced 27 November; the ECOWAS communiqué on Guinea-Bissau
  was dated 27 November), so the slate covers 6 regions; the 15th
  story is the Honduras bus crash in Latin America (Reuters,
  datelined Tegucigalpa, Nov 28; EFE carried the same toll).

## Verification

Each numbered story is dated 28 November 2026 UTC and carries a
single combined `SOURCE · STATUS` label. The statuses mean:
CONFIRMED — two or more independent sources, or one strong official
source; REPORTED — one credible outlet, not independently verified;
CLAIM — a single party's claim, reported as such; OFFICIAL — data
straight from the responsible institution (USGS for the Los Angeles
quake). Corrections: none. News cutoff: 28 Nov 2026, 23:59 UTC.
Not yet: Spain votes Sunday 29 Nov; OPEC+ meets 29 Nov; Qatar GP
Sunday 29 Nov; USSF-380 launches 29 Nov.

## Running it

`main.py` needs only the Python 3.13 standard library and makes no
network calls. It checks `entry.png` (1024×1024 PNG, at most 1 MiB),
copies it into `MAKEFUN_OUTPUT_DIR` (or `/output` when unset), and
confirms the copy matches byte-for-byte with SHA-256:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/ni28-out python3 main.py
```
