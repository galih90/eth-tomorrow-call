[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) [![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/galih90/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) [![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/galih90/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

One committed ETH call for tomorrow (10 December 2026), written for the
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) bounty on make.fun.

> ETH pushes higher on December 10 as spot ETH ETFs flip back to net inflows. Invalidated if ETH trades below $1,398.00.

## Why this call

One thesis, not a recap. The direction is up, the catalyst is one
checkable fact — spot ETH ETF daily net flows, published every
session, so a reader can tell afterwards whether it happened — and the
invalidation is a single exact price, not a range. The level sits
~2.4% below the reference price at writing (ETH ~$1,432 on 9 December
2026, ~00:21 UTC: CoinGecko $1,431.92, Coinbase $1,431.84), close
enough to be a real test of the call and far enough that ordinary
noise does not kill it. A trade below $1,398.00 would mean the flow
story failed and the sellers are back in charge.

## Run

```sh
python3 main.py
```

This writes `entry.txt` containing the call above (and the same bytes
to `/output/entry.txt`, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set)
and prints it to stdout. The program is deterministic: no network, no
wall-clock time, no randomness — every run writes the exact same
bytes. The call is 2 sentences and 118 characters, inside the
bounty's 1–240 character gate.

## Credits

Original entry by galih90 for the make.fun "ETH Tomorrow: Sharpest
Price Call Wins" bounty. Licensed under the MIT License — see
[LICENSE](LICENSE).
