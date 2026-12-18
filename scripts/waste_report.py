#!/usr/bin/env python3
"""Cost and waste per concept for one ad test, from the media cost ledger.

Usage: python3 scripts/waste_report.py <test-id> [--ledger PATH]

Counts charged jobs only (refunded rows cost nothing). A row is waste when its
status says rejected or failed; keeper/alternate/generated rows are not (generated
= intermediates such as plates and references that fed a keeper). Rows missing a
concept are listed as "?" so untagged jobs show up instead of vanishing.
Rule and history: CLAUDE.md "Frame gate before any clip; measure waste".
"""
import argparse, csv, collections, sys
from pathlib import Path

LEDGER = Path(__file__).resolve().parents[1] / "marketing/facebook-ads/media-cost-ledger.csv"


def price(row):
    try:
        return float(row.get("price_usd") or 0)
    except ValueError:
        return 0.0


def is_waste(row):
    s = (row.get("status") or "").lower()
    return "reject" in s or ("fail" in s and "refund" not in s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("test_id")
    ap.add_argument("--ledger", default=str(LEDGER))
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(a.ledger)) if r.get("test_id") == a.test_id
            and (r.get("charge_status") or "charged") != "refunded"]
    if not rows:
        sys.exit(f"no charged rows for {a.test_id}")
    # concept -> kind -> [jobs, cost, waste jobs, waste cost]
    t = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0, 0, 0.0]))
    for r in rows:
        kind = "clip" if r.get("media_type") == "video" else (r.get("media_type") or "?")
        for c in (r.get("concept") or "?", "ALL"):
            cell = t[c][kind]
            cell[0] += 1; cell[1] += price(r)
            if is_waste(r):
                cell[2] += 1; cell[3] += price(r)
    print(f"{a.test_id}: cost and waste per concept (charged jobs)\n")
    print(f"{'concept':8} {'kind':6} {'jobs':>5} {'cost':>8} {'rejected':>9} {'waste $':>8} {'waste %':>8}")
    for c in sorted(t, key=lambda x: (x == "ALL", x)):
        tot = [0, 0.0, 0, 0.0]
        for kind, v in sorted(t[c].items()):
            print(f"{c:8} {kind:6} {v[0]:5} {v[1]:8.2f} {v[2]:9} {v[3]:8.2f} {100 * v[3] / v[1] if v[1] else 0:7.0f}%")
            tot = [x + y for x, y in zip(tot, v)]
        print(f"{c:8} {'TOTAL':6} {tot[0]:5} {tot[1]:8.2f} {tot[2]:9} {tot[3]:8.2f} {100 * tot[3] / tot[1] if tot[1] else 0:7.0f}%\n")


if __name__ == "__main__":
    main()
