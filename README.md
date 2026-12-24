# fomo-referral-code

Fomo referral code CODE10: what it is, how to enter it, the after-signup
rule, and a registry of 117 Fomo referral codes. Fee tables are supporting
data for the discount, not the headline.

## What CODE10 gives you

A Fomo referral code is the username of the person who referred you. Fomo
Help Center #15171268 (updated 10 Nov 2026) states that a referral code
gives 10% off the percentage fee rate: 0.50% becomes 0.45%.

- $200 trade: $1.00 with no code, $0.90 or $0.95 with CODE10 (zone $190
  to $211, unresolved)
- $250 trade: $1.25 with no code, $1.13 with CODE10
- $1,000 trade: $5.00 with no code, $4.50 with CODE10

The discount applies to the percentage rate only. It does not change the
under-$190 Solana schedule ($0.10, 2%, $0.95), the 0.05% rate on select
major tokens, network fees, or token taxes. The referrer earns 25% of the
fee you pay. CODE10 was verified live by the site owner in the Fomo app
on 29 Nov 2026: the 10% discount applied.

## How to enter CODE10

The code must be in before your first trade. Open
[fomo.family/r/CODE10](https://fomo.family/r/CODE10) first, on the phone
you will trade on, then install the app from the real store (App Store
"fomo - never miss out" by FOMO Labs Inc, or Google Play "fomo" by fomo
Labs Inc), sign in with Apple ID or Google, and enter CODE10 when the app
asks at login. On the web there is no code box: the code from the link
applies on its own after login. Before you trade, check Profile, Account,
Edit profile: the Account referrer line should show @CODE10. Then check
the fee line on a trade preview of $190 or more: with the code active it
reads 0.45%.

## Can a code be added after signup?

Yes, but only until your first trade. Signed up and not traded: log in
again, the app asks for a code. Signed up through a link with no referrer
recorded: support can attach CODE10, and only before your first trade.
Already traded: no, the window closed at the first trade. A referrer
already recorded: no, it cannot be removed or changed. The Help Center
states: "A referrer that is already recorded cannot be removed or
changed to a different one." One guide gets this wrong: fomo-trading.com
says a recorded referrer can be changed through support. The article says
the opposite (checked 2 Dec 2026).

## Registry: 117 codes

`data/fomo-referral-code-registry.csv` and
`data/fomo-referral-code-registry.json`: 117 Fomo referral codes with the
claim, the source and the verdict for each. Honest 10%: 39. Inflated
claim: 16. Cashback promise: 2. AI report only: 33. No footprint: 20.
Dead: 2. Suspicious: 2. This site: 3. A code loading on the invite page
proves nothing: the invite page renders for any string.

## CODE10 vs DEAL vs JOIN2026

- CODE10: 10% off, $4.50 per $1,000. Verified live in the app.
- DEAL: 17.5% cashback promised, $3.71 per $1,000 IF paid. No payout
  proof; payout log page returns 404 (checked 8 Dec 2026). Only
  documented payment is $700 in flat $50 upfront payments, Sep-Oct 2026.
- JOIN2026: 15% cashback promised, $3.83 per $1,000 IF paid. No payout
  proof; first round fell due 1 Dec 2026, payouts rescheduled to Jan
  2027 (monthly from 1 Jan, weekly from 3 Jan).

A certain 10% now beats an uncertain cashback paid later. Never claim a
code does not pay. Only that no payout proof is published.

## Files

- `index.html`: the referral index page, published on GitHub Pages.
- `data/fomo-referral-code-registry.csv` and
  `data/fomo-referral-code-registry.json`: the 117-code registry.
- `data/fomo-fee-schedule.csv` and `data/fomo-fee-schedule.json`:
  supporting fee data (Solana lowest-fee route, other routes, 8 other
  chains including Ink (nine in total, one balance), perps, lowered-fee majors). Fee bands checked 1 Dec 2026; Ink added 23 Dec 2026.
- `CHANGELOG.md`: every number change, dated.
- `scripts/verify_fomo_fees.py`: recomputes the fees and the cashback
  maths and checks the CSV rows. Run `python3 scripts/verify_fomo_fees.py
  --verify-csv`.

## Sources

- Fomo Help Center #15171268, How referral codes and fee discounts work,
  updated 10 Nov 2026.
- Fomo Help Center #14436214, Trading fees on fomo, updated 9 Nov 2026.
- Fomo Help Center #15453645, Perps Trading Fees, updated 5 Nov 2026.
- Fomo Help Center #14436791, Sending to another fomo user, updated
  3 Nov 2026.
- Fomo Help Center #14478825, The affiliate and creator program, updated
  20 Nov 2026.
- Fomo Terms, 26 Oct 2026, section 8.3.

## Elsewhere

- [CODE10 data hub](https://xzxmuserver.github.io/code10/)
- [Full guide at referralcode.site](https://referralcode.site/)
- [Fee calculator source](https://github.com/xzxmuserver/code10-fee-calculator)
- [Sign up with CODE10](https://fomo.family/r/CODE10)

## Disclosure

This repo is not affiliated with Fomo. The author earns 25% of the fees
from people who sign up with CODE10, paid out of the fee already charged,
at no extra cost to the user. Use CODE10 through
[fomo.family/r/CODE10](https://fomo.family/r/CODE10) before your first trade.

## License

MIT. See LICENSE.
