[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/tuanluongtmdt/news-image-20261205-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/tuanluongtmdt/news-image-20261205-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Page — 5 December 2026

A newspaper front page that sums up Saturday 5 December 2026's world news in a single 1024×1024 image: a masthead dated "SATURDAY · 5 DECEMBER 2026" over five labelled panels, each with a short headline, a one-line summary, and its source. The five stories are: a grenade attack injuring Lebanese soldiers amid Hezbollah protests (Al Jazeera); Bitcoin falling below $50,000 on mounting encryption-security concerns (Wall Street Journal); former Trump adviser John Bolton sentenced to six months in prison for mishandling classified material (BBC); the US Supreme Court declining to stop the Fort Hood attacker's execution, set for 5 December (BBC); and North Korean leader Kim Jong Un concluding his first state visit to China after talks with Xi Jinping. A small strip at the foot adds the World Chess Championship Game 9 draw (Gukesh vs Sindarov, Sindarov still leading) and the WMO warning that a supersized El Niño will persist into 2027.

## Run

```sh
python3 draw_news.py   # regenerate entry.png (PIL, stdlib otherwise)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) after checking it exists, has PNG magic bytes, and is ≤ 1 MiB. The output is byte-identical on repeated runs.
