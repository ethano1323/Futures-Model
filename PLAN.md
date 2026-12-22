# Futures-Edge: plan

## Decisions (Ethan, Dec 21, 2026)
| Area | Decision |
|---|---|
| Leagues, build order | NBA → NHL → CBB → MLB → NFL → CFB |
| Markets | All futures. Overs, unders, "miss playoffs". No prediction markets |
| Sizing | Risk whatever profits **$50** (+100 = $50, +500 = $10, +5000 = $1). Longest price: +5000 |
| Exposure | No cap; Ethan decides |
| Injuries | Automatic; Ethan confirms return dates for stars |
| Prices | Use whatever books are free; Ethan compares his own books to "bet at X or better" |
| Exits | Hold to the end; no hedge alerts |
| Proof | Data check → backtest → paper trade until proven |

## Known before the first run (Dec 21, 2026)
| Finding | Detail |
|---|---|
| ESPN futures (DraftKings) | Stored copies from Oct-Dec 2026. NBA: title, conference, division, cup, awards. NFL: title, conference, division, awards. CFB: title, 9 conference markets, reach semifinal/final, awards. CBB: title, Final Four, 10 conferences, award. **NHL: only the Hart Trophy.** MLB 2026: title + leagues, old ESPN BET label |
| No free feed found | Win totals and make/miss playoffs, any league. The model shows a fair price instead |
| Price history | Sports Odds History: NFL title odds before each of 18 weeks (2024 checked); NBA and NHL about monthly plus playoff rounds (2024-25 checked). CBB, CFB, MLB unchecked |
| Injuries | ESPN lists an expected return date (NBA checked) |

## Model design
1. **Market rating:** team strength implied by recent game lines (opponent-adjusted, recent games weigh more).
2. **Stat rating:** EPA (NFL/CFB), xG + goalies (NHL), adjusted efficiency (NBA/CBB), run value + starters (MLB). Kept only as far as it improves on the market rating.
3. **Health path:** each star's value removed until his expected return date, not for the whole season.
4. **Simulation:** 10,000+ runs of the remaining schedule, tiebreakers and bracket, with uncertainty in the ratings themselves so favorites aren't overrated.
5. **Fair price:** one simulation prices every team market. Book margin removed with a method that allows for longshots being overpriced.
6. **Anchoring:** final probability = market moved part of the way to the model. The weight is fitted.
7. **Overreaction signal:** futures price move minus the move the rating change explains, over 1-4 weeks.

Awards (MVP etc.) aren't team-strength markets. They are archived now and get their own test last.

## Backtest rules (written before seeing results)
- Walk-forward only. Early seasons choose settings; the later seasons are only for checking.
- Each league and market type is judged separately.
- **Three tests:** (1) model vs. no-margin market on log loss; (2) after an unexplained move, does the price drift back over the next 2-6 weeks; (3) ROI at real prices with $50-to-win stakes.
- Test 2 matters most: a league has one champion a year, but thousands of weekly prices.
- Price drift is a signal test. Ethan holds to the end, so ROI is always graded on the final result.
- Bets on the same team or same title market in a season count as one correlated position.
- **PROVEN:** profitable in both periods, pooled z ≥ 2.5, then a profitable paper record. Titles alone probably can't reach this, so expect PROMISING at best there.

## Phases
0. Data check + daily archive (this release). 1. Backtest, NBA and NHL first; NFL next because it has weekly history. 2. Site with plays, fair prices and paper tracker for passing markets.
