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

## Phase 0 results (Dec 21, 2026)
| Finding | Detail |
|---|---|
| Live prices (DraftKings via ESPN) | Title in all 6 leagues. Conference + division: NBA, NHL. Conference: CBB. Division + make playoffs: NFL. Reach a round: CBB, CFB. Win totals: none |
| NFL conference | Listed as missing, but 3 "title" markets were found, so it's probably a label problem. The Phase 1 report prints the names |
| Book margin (median) | Title 16-40% (CBB worst), conference 18-19%, division 6-10%. CFB title was 10% with 8 teams left |
| Price history | In-season dates per season: NFL 18, CFB 12, NBA 7, NHL 6, MLB 6, CBB 4. Titles, conferences and divisions |
| Past game lines | The check returned 0 for every league because ESPN now rejects date ranges. Fixed. Lines found elsewhere: NFL 2000+, NBA 2013+, CFB 2014+, CBB 2015-23 and 2026, NHL 2020+, MLB none |
| Injuries | Return dates: NBA, NHL, MLB 100%; NFL 27%; CFB, CBB no usable feed |
| Odds API | Secret not found on the first run |

## Phase 1 design
- **Prices:** last preseason price plus every regular-season date. Playoff-round prices aren't used.
- **Ratings:** results rating + game-line rating, rebuilt before each date with a one-day lag. Settings were tuned on game results, never on futures.
- **Injuries:** no history exists, so they enter only through game lines, which move when a star is out. MLB has no lines, so it has no injury signal.
- **Model:** who wins each market, given price, both ratings, recent form, the last price move and the last rating move. Trained only on earlier seasons.
- **Rules, fixed before seeing results:** D1 price dropped 22%+ while the rating held; D2 any 22%+ drop; V1/V2/V3 model EV of 5/10/20%+. Baseline and price-rise bets are shown as controls.
- **Periods:** to 2018 and 2019 on. One bet per team per market per season.
- **Not covered:** win totals and make-playoffs (preseason prices only, so they can't test overreaction) and awards. Teams missing from a board are ignored.
- **Tests on fake prices:** a planted overreaction was found; 7 of 7 fair-price runs approved no rule.

## Full model design (Phase 2, if Phase 1 passes)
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
- **Three tests:** (1) model vs. recalibrated market on log loss; (2) after a move, does the price drift back at the next snapshots; (3) ROI at real prices with $50-to-win stakes.
- Test 2 matters most: a league has one champion a year, but thousands of weekly prices.
- Price drift is a signal test. Ethan holds to the end, so ROI is always graded on the final result.
- All bets in one league and season count as one cluster, because their results are linked.
- **PROVEN:** profitable in both periods, pooled z ≥ 2.5, then a profitable paper record. Titles alone probably can't reach this, so expect PROMISING at best there.

## Phases
0. Data check + daily archive (done). 1. Backtest, all 6 leagues at once (v0.2, waiting on the first real run). 2. Site with plays, fair prices and paper tracker for passing markets.
