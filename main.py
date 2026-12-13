"""Bitcoin next Friday: one number, one reason.

Draft thinking / derivation (flows, not charts):
- Spot BTC ~$47,626 on 2026-12-13.
- US spot BTC ETFs took in +$571M net last week, snapping a six-week
  $7.78B outflow streak. $571M / $47,600 ~= 12,000 BTC of forced spot
  buying by ETF issuers -- that bid is what stopped the drain.
- But the turn is fragile: Thu -$41M and Fri -$197M = $238M left in
  two days (FBTC -$121.4M, IBIT -$75.8M on Fri alone), i.e. ~42% of
  the week's inflow already handed back.
- Interlock: 12,000 BTC bought near $47,600 lifts price, but $238M
  of late-week selling caps momentum, so Friday settles only ~2.8%
  above spot and below the round $49,000 wall: $48,940.
- Invalidation: another >$200M outflow day breaks it back to $47k.
"""

ENTRY = (
    "$48,940 next Friday: $571M of ETF inflow bought ~12,000 BTC near "
    "$47,600 and snapped a $7.78B six-week drain, but $238M left "
    "Thu-Fri, capping it under $49,000."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
