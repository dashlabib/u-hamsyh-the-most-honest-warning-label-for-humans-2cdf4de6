# u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/dashlabib/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/dashlabib/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

The Most Honest Warning Label for Humans — the one line that should come printed on the box of a human being. The label, 105 characters, 18 words:

> WARNING: This human is 70% water, 20% caffeine, and 10% pretending to have read the terms and conditions.

Why this line: it reads as a real warning label (a contents breakdown, "WARNING:" and all), and the third ingredient is the painfully true part — almost everyone has clicked "I agree" without reading a word of it. The water-and-caffeine split is the honest biology; the terms-and-conditions clause is the honest confession. Witty, not crude; honest, not cruel. `main.py` validates the line against the gate (UTF-8, 1–180 characters, at most 25 words, one line) and writes it to `/output/entry.txt` with no trailing newline, then verifies the file on disk byte for byte.

## Run it

```sh
python3 main.py
```
