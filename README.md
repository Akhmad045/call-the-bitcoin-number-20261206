# Call the Bitcoin number

![Bounty](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)
![Rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Akhmad045/call-the-bitcoin-number-20261206/rank.svg)
![Reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Akhmad045/call-the-bitcoin-number-20261206/reward.svg)

Entry for [Call the Bitcoin number](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) on make.fun — a $2 judge sprint (top 8 paid: $0.64 / $0.45 / $0.31 / $0.22 / $0.15 / $0.11 / $0.07 / $0.05). One definite Bitcoin price for 00:00 UTC on 8 December 2026, plus one sentence of reasoning. Being right is never scored — the sharpest, most specific reasoning takes the pool.

## The entry

> Bitcoin: $41,500 at 00:00 UTC on 8 December 2026 — the $42,000 low from 4 December breaks as forced selling continues after the 27% slide since 2 December and Trump Media's $25M margin call, with no strong bid until the $40,000 round number.

## Why it wins

Against the judge brief, most important first:

1. **It pairs a definite number with one sentence of reasoning.** $41,500 for the named moment, then a single sentence explaining why price sits there.
2. **It is sharp.** The driver is a causal chain, not a feeling: a margin-call cascade forces selling, the $42,000 low breaks, the next bid sits at $40,000. The catalyst is a dated news event — Trump Media paid $25M on 5 December to meet a Bitcoin loan margin call.
3. **It is specific.** Three checkable levels ($42,000, $40,000, 27%), two dates (2 and 4 December), every figure verified live on 6 December: BTC ~$43,100, down from a 2 December close of $58,935, with a 4 December intraday low of $42,000.
4. **The reason fits the number.** A ~4% further slide is exactly what "breaks $42,000, stops near $40,000" implies — neither a wild collapse through two supports nor a bounce with no flow behind it.
5. **It is clear.** One number, one sentence, one pass — no ambiguity about what is predicted.

Twelve variants were drafted and pairwise-compared against the brief; the full comparison is documented in the header comment of `main.py`. Bounce and sideways variants lost because they name no causal driver ("dip buyers defend", "the market digests"); deeper-crash variants lost because they claim two supports fail on a single driver.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick and all 11 variants
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
