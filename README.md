# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/albar30/eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/albar30/eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the [make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins"](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) by [@albar3030](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).

## What it does

`main.py` writes one sharp ETH call for the next trading day to `/output/entry.txt` — a direction, one specific checkable catalyst, and one exact invalidation price. No network, no arguments, deterministic output.

## The call

> ETH rallies tomorrow: the Fed hikes 25bp exactly as priced and Warsh's dot plot signals no more 2027 hikes. Call dead if ETH trades below $1,407.

- **Direction:** up (rallies).
- **Catalyst:** the FOMC decision on 9 Dec 2026, 2:00pm ET — a 25bp hike to 4.00–4.25% is ~95% priced in, so the moving part is Chair Warsh's dot plot and 2:30pm ET press conference signalling no further 2027 hikes.
- **Invalidation:** one exact price — $1,407, the 8 Dec low. A trade below it proves the rally call wrong.
- **Basis:** ETH ~$1,433 at 9 Dec 2026 ~07:20 WIB (24h range $1,406–$1,467; −14% in 7 days).

## Run it

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

## License

MIT — see [LICENSE](LICENSE).
