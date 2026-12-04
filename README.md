# The World Today — 4 December 2026, in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/syarifuddin14okt-svg/make-fun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/syarifuddin14okt-svg/make-fun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A program that writes one image summing up the world's news of
Friday 4 December 2026 to `/output/entry.png`, for make.fun's
"News Image 2026-12-04" bounty (news-image-20261204, $100, 50 paid places).

The front page leads with Kim Jong Un arriving in Beijing by armoured
train for his first state visit to China, then a tsunami warning after
a magnitude 7.5 quake off Alaska's Aleutian Islands, India passing its
women's reservation bills, Nvidia's chief grilled at the U.S. Senate,
the strongest El Niño ever recorded, the UAE quitting the Sudan Quad,
and an IN BRIEF strip (Gukesh's Game 7 draw, the Mexico 6.8 quake, the
Myanmar bus crash, Nepal's flood toll). The photos are AI-generated
illustrations, composed with the day's reported headlines in
`compose_page.py`; the text is rendered crisply by the script, never by
the image model, so nothing is garbled.

Run it (Node 22, standard library only):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` copies the finished `entry.png` to the output folder
unchanged on every run, after gating it first: it must be a whole PNG,
at most 1024 by 1024 pixels and at most 1 MiB, and the copy is verified
byte-for-byte against the source by sha256. Deterministic, no network,
no model call, no randomness. The image is 1024x1024, 613,702 bytes.

License: MIT (see LICENSE).
