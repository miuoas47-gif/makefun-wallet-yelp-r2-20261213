# Your Wallet's One-Line Yelp Review of Your Spending

![make.fun](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.svg?owner=miuoas47-gif&repo=makefun-wallet-yelp-r2-20261213)
![rank](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/rank.svg?owner=miuoas47-gif&repo=makefun-wallet-yelp-r2-20261213)
![reward](https://make.fun/badge/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd/reward.svg?owner=miuoas47-gif&repo=makefun-wallet-yelp-r2-20261213)

A rank-defense entry for the make.fun bounty
[u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd](https://make.fun/bounty/u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd):
a single-line Yelp review (200 characters or fewer, star rating
included) written from the wallet's point of view. Instead of a
generic list of purchases, it hangs on one specific, damning habit —
the case bought for a phone its owner does not own yet — and ends
with the wallet quietly requesting a transfer.

## Run

```sh
python3 main.py
```

No arguments are needed. The program validates that the review is a
single line of at most 200 characters with a five-star rating,
prints it, and writes it with a trailing newline to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR`, or in the current directory when that variable
is unset. Output is deterministic: repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/) · referral code: `6gvkzysc`
