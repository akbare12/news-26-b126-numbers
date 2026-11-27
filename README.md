# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b126-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b126-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up 26 November 2026 in world news: **50 stories, 10 regions**.
Layout V122 (numbers-only, by-the-numbers front page): masthead + DATE CHECK
strip + timeline, cards 5×2 and an ALSO band of 37 more stories on the left,
three heroes stacked on a right rail, and a full-width map strip with 12
numbered pins at the bottom.

## Top stories (verified against the 26 Nov 2026 canon)

1. **Macy's 100th Thanksgiving Parade postponed** — first weather
   postponement ever; the parade moves to Saturday 28 Nov, 08:30 ET, as
   60 mph gusts hit New York City. [C]
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** —
   a supertanker carrying 2M barrels is said ablaze off Khasab; UKMTO logs
   a projectile blast 50 nm west of Dubai. [CL]
3. **Trump tariffs: markets rebound** — STOXX 600 +1.6% and MSCI +0.4% as
   new duties on 14 partners are judged milder than feared. [C]

Every card and every ALSO item carries a literal tag: `[C]` confirmed,
`[R]` reported, `[CL]` claim. The DATE CHECK strip lists the seven stories
deliberately excluded because they are not 26 Nov news (COP31 failed
22 Nov; Shenzhou-24, the Cairo tanker, the Cartagena hostages, the
Australia–Solomon pact and the UK energy rise are 25 Nov; Huawei was
convicted 24 Nov). Items dated 25 Nov are marked `[CL]` with "25 Nov"
in the text.

## How it is built

- `gen.py` (Pillow, build-time only) renders `entry.png` — 1024×1024 px,
  under 1 MiB. It asserts every string fits its box (no silent truncation),
  hero decks fit fully above their WHY IT MATTERS lines, map pins sit at
  least 15 px apart, timeline items are at most 28 characters, and no
  label collides with a header. The render is deterministic: running
  `gen.py` twice produces a byte-identical `entry.png`.
- `main.py` is stdlib-only (os/shutil/sys/hashlib): it copies the committed
  `entry.png` into `MAKEFUN_OUTPUT_DIR`. The grader runs stdlib-only, so
  `main.py` must not import Pillow or anything else third-party.

## Verification

```sh
python3 gen.py            # renders entry.png, all layout asserts must pass
python3 main.py           # copies entry.png into ./out (or $MAKEFUN_OUTPUT_DIR)
```

Sources: Reuters, AP, BBC, CNN, Xinhua, NPR, ONS, UKMTO, FCC, KCNA —
figures as reported 26 Nov 2026.
