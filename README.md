# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/layerport/eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/layerport/eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on make.fun.

## The call

> Long ETH for tomorrow: US spot ETH ETFs log a net-inflow day and ETH reclaims $1,450. Wrong if ETH trades at $1,375.00.

The call commits to one direction (long), names one checkable catalyst
(a net-inflow day for US spot ETH ETFs), and pins the invalidation to one
exact price ($1,375.00) — set about 3.9% below the live ETH price of
$1,430.76 observed on 9 December 2026.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8, no trailing
newline). Python 3.13 standard library only; deterministic, no network,
no clock, no randomness.
