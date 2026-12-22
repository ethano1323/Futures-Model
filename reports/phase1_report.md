# Futures-Edge: Phase 1 backtest

822 markets, 79,301 prices, seasons 2008-2026. Stakes: to win $50, longest price +5000. One bet per team per market per season, held to the end.

## 1. Verdict

Seasons to 2018 are the first test; 2019 on is the check. PROVEN = profitable in both with pooled z ≥ 2.5 (paper trading still required). PROMISING = both profitable, z ≥ 1.5.

| Rule | Bets | Wins | Staked | Profit | ROI to 2018 | ROI since | ROI all | z | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| A0: Every team (baseline) | 7,396 | 804 | $104,051 | $-11,839 | -10.6% | -13.0% | -11.4% | -6.8 |  |
| D1: Price dropped, rating steady (your theory) | 2,793 | 189 | $16,849 | $-4,391 | -30.9% | -21.1% | -26.1% | -6.9 | fail |
| D2: Any big price drop | 4,023 | 268 | $24,079 | $-6,454 | -30.4% | -22.9% | -26.8% | -8.4 | fail |
| H1: Any big price rise (control) | 4,152 | 445 | $56,619 | $-5,840 | -11.2% | -9.3% | -10.3% | -4.3 |  |
| V1: Model EV 5%+ | 628 | 166 | $14,379 | $+812 | +8.8% | +4.3% | +5.6% | +1.0 | weak |
| V2: Model EV 10%+ | 385 | 95 | $7,139 | $+286 | +9.4% | +1.4% | +4.0% | +0.5 | weak |
| V3: Model EV 20%+ | 132 | 23 | $1,850 | $-136 | -11.4% | -5.7% | -7.3% | -0.5 | fail |

## 2. Do futures overreact?

After a price moves, does it keep going (+) or come back (-)? Fair prices would show 0. "Skip" leaves one snapshot between the two moves, so a single bad price can't create a false reversal. Trust Skip more.

| League | Prices | Next move per +10% move | z | Skip version | z |
|---|---|---|---|---|---|
| All | 37,065 | +0.2% | +1.1 | +0.3% | +1.9 |
| CBB | 1,750 | +1.3% | +3.5 | -0.6% | -0.8 |
| CFB | 5,565 | -0.5% | -1.2 | -0.3% | -2.0 |
| MLB | 4,178 | +0.8% | +1.7 | +0.2% | +0.6 |
| NBA | 3,960 | +0.5% | +1.5 | +0.0% | +0.0 |
| NFL | 17,337 | -0.1% | -0.2 | +0.5% | +2.4 |
| NHL | 4,275 | +0.2% | +0.4 | +0.6% | +1.2 |

## 3. What the market misses

Who actually won, compared with the no-margin price. A positive weight means teams high on that input won more often than their price said. |z| of 2.5+ counts as a signal.

| Input | Weight | z | Reading |
|---|---|---|---|
| Market price (1 = fair) | 0.88 | -2.1 | calibration only: also reflects how the book margin is removed, so not a signal |
| Team rating (game lines) | +0.329 | +4.1 | market underrates it |
| Results better than lines | +0.165 | +1.7 | no reliable signal |
| Hot/cold in last week or so | +0.026 | +0.5 | no reliable signal |
| Futures price just rose | +0.058 | +1.0 | no reliable signal |
| Rating just rose | +0.076 | +1.2 | no reliable signal |

Model vs. the market price alone (recalibrated the same way), on seasons it had never seen: +5.29 log-likelihood over 637 markets (z +2.1). Above 0 means ratings and price moves add information.

## 4. By league

Read these as clues, not proof: with this many cells, a few look good by luck.

| League | D1 bets | D1 ROI (to 2018 / since) | D1 z | V2 bets | V2 ROI (to 2018 / since) | V2 z |
|---|---|---|---|---|---|---|
| CBB | 241 | -52.0% / -85.7% | -5.9 | 4 |  / -100.0% |  |
| CFB | 386 | -62.7% / -19.6% | -4.0 | 5 |  / -100.0% |  |
| MLB | 344 | -4.7% / +21.0% | +0.2 | 68 | +44.8% / +16.1% | +1.2 |
| NBA | 334 | -52.9% / -17.0% | -3.1 | 82 | -4.0% / -9.8% | -0.6 |
| NFL | 1127 | -30.1% / -20.1% | -5.3 | 119 | +0.4% / +2.7% | +0.1 |
| NHL | 361 | -13.4% / -21.3% | -1.3 | 107 | +7.2% / +13.1% | +1.1 |
| title | 862 | -48.5% / -34.8% | -5.1 | 102 | +28.2% / +6.0% | +0.6 |
| conference | 1147 | -39.5% / -16.8% | -4.0 | 154 | +8.8% / -5.9% | -0.0 |
| division | 784 | -22.2% / -20.8% | -4.8 | 129 | +5.8% / +3.7% | +0.4 |

## 5. Where the book's margin bites (betting every team once, first price)

| Price | Bets | Wins | ROI |
|---|---|---|---|
| Odds-on | 299 | 174 | -6.5% |
| +100 to +300 | 852 | 248 | -12.5% |
| +301 to +1000 | 2,131 | 256 | -15.8% |
| +1001 to +2500 | 2,344 | 97 | -26.2% |
| +2501 to +5000 | 1,770 | 29 | -36.6% |

## 6. Data health

- Tables read: 901; skipped for unclear dates: 61; no winner marked: 18; undated columns: 7
- Prices on incomplete boards (not used): 0.1%

| League | Markets | Snapshots per market | Median margin | Names matched | Seasons rated from game lines | Not matched (most common) |
|---|---|---|---|---|---|---|
| CBB | 90 | 1 | 39% | 99.3% | 9 of 18 | FIELD, U Mass, Southeast Missouri, Presbyterian College, St Francis (BKN), Massachusetts-Lowell, UT Rio Grande, North Carolina A T |
| CFB | 160 | 1 | 21% | 99.5% | 12 of 18 | Sourth Florida, FIELD, UT San Antonio |
| MLB | 109 | 6 | 19% | 100.0% | 0 of 19 |  |
| NBA | 156 | 6 | 13% | 100.0% | 14 of 18 |  |
| NFL | 190 | 16 | 12% | 100.0% | 18 of 18 |  |
| NHL | 117 | 6 | 20% | 100.0% | 7 of 17 |  |

Today's ESPN market names, so Claude can confirm the labels: MLB World Series Winner = title; NFL AFC Champion = conference; NFL AFC North Division Winner = division; NFL AFC West Division Winner = division; NFL Most Regular Season Rushing Yards = other; NFL NFC Champion = conference; NFL NFC East Division Winner = division; NFL NFC North Division Winner = division; NFL NFL - Team To Win Most Games (reg. season) = other; NFL NFL - To Make the Playoffs = make/miss playoffs; NFL Super Bowl Winner = title

Price history: [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/). Game results: nflverse, sportsdataverse, ESPN. Not financial advice.
