# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/huangwenlun1-cmyk/btc-next-friday-call/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/huangwenlun1-cmyk/btc-next-friday-call/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin USD price for Friday, December 18, with one concrete
reason behind it:

> Bitcoin closes Friday, December 18 at $51,850, as crowded net-short
> futures cover after the Q4 liquidation washout left sentiment at
> extreme fear.

The reasoning is positioning, not mood: after a deep Q4 liquidation
washout, futures positioning sat net short while sentiment was at
extreme fear. That is a crowded trade on one side, and covering it
means buying back — the flow that carries the price to the number
above by Friday's close.

## Run

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt` (UTF-8, mode 0644). Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Standard library only, no network. `main.py` validates the line before
writing: 1–160 characters, not only whitespace, exactly one dollar
figure.
