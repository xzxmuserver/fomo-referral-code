#!/usr/bin/env python3
"""Verify Fomo spot fees and the cashback maths in this data repo.

Spot bands come from Fomo Help Center #14436214 (Solana lowest-fee route).
Referral discount: 10% off the percentage rate only, 0.50% to 0.45%
(HC #15171268). The $190 to $211 zone is unresolved: the Help Center says
the percentage rate applies from $190, but the exact fee at $200 is
$0.90 or $0.95 depending on where the 0.45% rate starts applying.

Perps (taker, tier 0, before funding): 0.095% per leg, which is 0.05%
Fomo fee plus 0.045% protocol fee (HC #15453645). A round trip is about
0.19%, or about $1.90 per $1,000 of notional. No referral discount on perps
is verified.

Cashback is not paid by Fomo. Two code owners promise it from their own
referral share: DEAL promises 17.5% (raised from 12.5% on 1 Dec 2026),
JOIN2026 promises 15%. Net fee per $1,000 IF paid: DEAL $3.71, JOIN2026
$3.83. Neither cashback has been proven paid at the promised rate.
DEAL's payout log page returns 404, checked 3 Dec 2026.

Usage:
    python3 scripts/verify_fomo_fees.py
    python3 scripts/verify_fomo_fees.py --size 250
    python3 scripts/verify_fomo_fees.py --size 1000 --chain evm --json
    python3 scripts/verify_fomo_fees.py --verify-csv

Fee bands checked 1 Dec 2026. Cashback claims re-verified live 3 Dec 2026.
"""

import argparse
import csv
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
CASHBACK_RATES = {"DEAL": Decimal("0.175"), "JOIN2026": Decimal("0.15")}


def money(value):
    """Round a Decimal to cents, half up, and format as $x.xx."""
    return f"${value.quantize(CENT, rounding=ROUND_HALF_UP):.2f}"


def fee_without_code(amount):
    """Spot fee in USD without any referral code (Solana lowest-fee route)."""
    amount = Decimal(str(amount))
    if amount < 5:
        return Decimal("0.10")
    if amount < Decimal("47.50"):
        return amount * Decimal("0.02")
    if amount < 190:
        return Decimal("0.95")
    return amount * Decimal("0.005")


def fee_with_code10(amount):
    """Spot fee in USD with CODE10. Returns None in the unresolved $190-$211 zone."""
    amount = Decimal(str(amount))
    if amount < 190:
        return fee_without_code(amount)
    if amount < 211:
        return None
    return amount * Decimal("0.0045")


def fee_evm(amount, with_code):
    """Spot fee on the other 8 chains (incl. Ink, added 23 Dec 2026): percentage rate with a $0.95 floor."""
    amount = Decimal(str(amount))
    rate = Decimal("0.0045") if with_code else Decimal("0.005")
    return max(amount * rate, Decimal("0.95"))


def perps_round_trip(amount):
    """Perps round trip, taker at tier 0, before funding: 0.19% of notional."""
    return Decimal(str(amount)) * Decimal("0.0019")


def cashback_net_fee(fee_with_code, cashback_rate):
    """Net fee after owner-paid cashback, if paid. Rate as a Decimal."""
    return fee_with_code * (1 - cashback_rate)


def verify_csv():
    """Recompute the headline numbers and compare them with the CSV rows."""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(here, "data", "fomo-fee-schedule.csv")
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    checks = []

    def check(name, got, want):
        ok = got == want
        checks.append((name, ok, got, want))
        print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got}, want {want}")

    check("$250 no code", money(fee_without_code(250)), "$1.25")
    check("$250 with CODE10", money(fee_with_code10(250)), "$1.13")
    check("$1,000 no code", money(fee_without_code(1000)), "$5.00")
    check("$1,000 with CODE10", money(fee_with_code10(1000)), "$4.50")
    check("$200 zone unresolved", fee_with_code10(200), None)
    check("DEAL net per $1,000 IF paid",
          money(cashback_net_fee(Decimal("4.50"), CASHBACK_RATES["DEAL"])), "$3.71")
    check("JOIN2026 net per $1,000 IF paid",
          money(cashback_net_fee(Decimal("4.50"), CASHBACK_RATES["JOIN2026"])), "$3.83")
    check("Perps $1,000 round trip", money(perps_round_trip(1000)), "$1.90")
    perps = [r for r in rows if r["route"].startswith("Perpetual")]
    check("CSV perps row says 0.095% per leg",
          "0.095% per leg" in (perps[0]["fee_without_code"] if perps else ""), True)
    pct = [r for r in rows if r["trade_size_min_usd"] == "190"]
    check("CSV $190 row says 0.45% from about $211",
          "0.45% from about $211" in (pct[0]["fee_with_code10"] if pct else ""), True)
    failed = [c for c in checks if not c[1]]
    print(f"{len(checks) - len(failed)}/{len(checks)} checks passed.")
    return 1 if failed else 0


def main():
    parser = argparse.ArgumentParser(description="Verify Fomo fees and cashback maths (CODE10 data repo).")
    parser.add_argument("--size", type=float, default=1000.0, help="Single trade size in USD")
    parser.add_argument("--chain", default="solana", choices=["solana", "evm"], help="Route: solana or evm")
    parser.add_argument("--trades", type=int, default=1, help="Number of identical trades")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    parser.add_argument("--verify-csv", action="store_true", help="Check the CSV rows against recomputation")
    args = parser.parse_args()

    if args.verify_csv:
        return verify_csv()

    if args.chain == "evm":
        no_code = fee_evm(args.size, False)
        with_code = fee_evm(args.size, True)
    else:
        no_code = fee_without_code(args.size)
        with_code = fee_with_code10(args.size)
    saved = None if with_code is None else (no_code - with_code) * args.trades
    out = {
        "chain": args.chain,
        "trade_usd": args.size,
        "trades": args.trades,
        "no_code_usd": str(no_code),
        "code10_usd": None if with_code is None else str(with_code),
        "saved_usd": None if saved is None else str(saved),
        "perps_round_trip_usd": str(perps_round_trip(args.size)),
        "deal_net_per_1000_if_paid_usd": "3.71",
        "join2026_net_per_1000_if_paid_usd": "3.83",
    }
    if args.json:
        print(json.dumps(out, indent=2))
        return 0

    with_str = "$0.90 or $0.95 (unresolved $190-$211 zone)" if with_code is None else money(with_code)
    saved_str = "?" if saved is None else money(saved)
    print(f"Trade ${args.size:,.0f} x {args.trades} ({args.chain}): no code {money(no_code * args.trades)}, "
          f"CODE10 {with_str}, saved {saved_str}.")
    print(f"Perps round trip ${args.size:,.0f}: {money(perps_round_trip(args.size))} with or without a code.")
    print("Cashback, if paid: DEAL 17.5% -> $3.71 per $1,000; JOIN2026 15% -> $3.83 per $1,000.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
