"""One-line BTC/USD close call for tomorrow (<=160 chars, one sentence).

Spot context (2026-12-11): BTC ~$46,296-$46,870, down ~4.5% after the
Dec 9 Fed hike and 3.7% inflation print; $46,000 flagged as the options-
expiry support into Dec 11 (Finnhub/CoinDesk/CryptoCompass, 2026-12-11).

12 divergent catalyst concepts, scored 1-5 on
novelty / specificity / legibility / twist / feasibility:
 1. Fed 2027 dots repricing, yields up          2/4/5/2/5
 2. Second straight spot-ETF outflow print      3/5/5/3/5
 3. Dec 11 options expiry strips $46k put wall  5/5/5/5/5
 4. Thin Saturday liquidity vacuum               3/4/5/3/5
 5. AI-tech equity selloff contagion             3/3/4/2/4
 6. Miner capitulation below realised price     4/4/3/4/3
 7. Stablecoin supply contraction, USDT dom. up  4/4/3/3/3
 8. $46k long-liquidation stop cascade          3/5/5/3/5
 9. Fear & Greed 5 oversold short squeeze       4/4/5/5/4
10. DXY breakout squeezes risk                  2/3/4/2/4
11. Whale exchange inflows, distribution        3/4/3/3/3
12. Year-end tax-loss harvesting                4/3/4/4/3

Best two developed:
 A. Bear continuation (3+4+8 chained): expiry removes the $46,000 put
    wall, dealer delta-hedging sells into thin Saturday books, stops
    under $45,000 cascade. Close $44,860 (-3.1% from ~$46,300 spot).
 B. Contrarian bounce (9): $46k holds, shorts cover into expiry pin,
    close $47,940. Rejected: fights the day's -4.5% trend, the Fed-hike
    tape and the first ETF outflow; a strategist judge stakes on the
    causal chain that matches the tape, not the squeeze hope.
Chosen: A. One catalyst (the expiry), exact level, direction down,
no hedging words.
"""

import os

LINE = (
    "BTC closes tomorrow at $44,860: the Dec 11 options expiry strips "
    "the $46,000 put wall, dealer delta-hedging hits thin Saturday "
    "books and $45,000 breaks."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
