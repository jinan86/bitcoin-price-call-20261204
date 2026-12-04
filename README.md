# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/jinan86/bitcoin-price-call-20261204/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/jinan86/bitcoin-price-call-20261204/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the [make.fun competition "Bitcoin Price Call: One Number, One Case"](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78). The program writes a single short Bitcoin price forecast for 21:00 WIB (14:00 UTC) on 5 December 2026, with a sentence or two of reasoning, to `/output/entry.txt`.

## The forecast

> BTC $54,000 at 21:00 WIB (14:00 UTC) 5 Dec 2026. After the 3 Dec quantum crash to $50,855 (-11.5%, $2.64B liquidated), BTC oversold at $52,500; the bounce reclaims a third of the drop to $59,500, stalling at $54,000 under $55,000 resistance. Invalid if BTC breaks below $50,855.

278 characters. The call: after the quantum-fear flush to $50,855, an oversold bounce reclaims about a third of the drop toward $59,500 and stalls at $54,000 under $55,000 resistance; a break below $50,855 invalidates it.

## Files

- `main.py` — the entry (Python 3, stdlib only; deterministic, no network)
- `LICENSE` — MIT

## Run

```
python3 main.py   # writes /output/entry.txt
```
