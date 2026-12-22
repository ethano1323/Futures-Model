# Futures-Edge, v0.2 (Phase 1 backtest)

Futures model for **NBA, NHL, CBB, MLB, NFL and CFB**. Current state:
- **Daily archive (automatic):** saves every free futures price and injury list each morning.
- **Phase 0 data check:** done Dec 21, 2026. Results are in `PLAN.md`.
- **Phase 1 backtest (new):** tests whether futures overreact and whether a ratings model beats them, on real prices back to 2008.

No live plays yet. A site gets built only for rules that pass.

## Upgrade from v0.1 (about 5 minutes)
1. **Upload:** unzip, then in the repo Add file → Upload files → drag in everything inside the folder → Commit. It replaces the old files and keeps your archive.
2. **Workflow:** open `.github/workflows/futures-data.yml` in the repo → pencil icon → select all, delete, paste the new `futures-data.yml` → Commit.
3. **Key (missed last time):** Settings → Secrets and variables → Actions → **Secrets** tab → New repository secret → name exactly `ODDS_API_KEY` → paste your key. The backtest doesn't need it; the Tuesday title odds do.
4. **Run:** Actions → **Futures data** → Run workflow → mode `backtest` → Run. The first run takes about 15-30 minutes; reruns take about 3.
5. **Read:** open `reports/phase1_report.md` and send the whole page to Claude.

If it stops partway, run it again. Finished pages are saved.

## How to read the report
| Section | Tells you |
|---|---|
| 1. Verdict | Which betting rules made money in both periods, at real prices, $50 to win |
| 2. Overreaction | Whether prices come back after a big move. Trust the **Skip** column |
| 3. What the market misses | Ratings, form and price moves, tested against who actually won |
| 4. By league | Clues only: with this many cells, a few look good by luck |
| 5. Margin by price | What betting everything would have cost at each price range |
| 6. Data health | Team names that didn't match, skipped tables |

## Modes
| Mode | Does | Odds API credits |
|---|---|---|
| `backtest` | Phase 1 report | 0 |
| `check` | Phase 0 report | up to 6 |
| `archive` | Today's prices | 0 (up to 6 on Tuesdays) |
| Daily, ~8:23 AM Central | Same as `archive` | about 26 a month |

Title pulls stop at 60 credits left, because the key is shared with your NFL (~210 a month) and CBB (~248) models.

## Files
| File | Does |
|---|---|
| `scripts/common.py` | Leagues, web access, odds math, parsers |
| `scripts/archive.py` · `data_check.py` | Daily snapshot · Phase 0 report |
| `scripts/history.py` | Pulls past futures prices (kept in GitHub's cache, not committed) |
| `scripts/names.py` · `ratings.py` | Team matching · results and game-line ratings |
| `scripts/backtest.py` | Phase 1 report |
| `games_1.csv` to `games_4.csv` | 230,000 past games, about 95,000 with a point spread or moneyline |
| `tests/` | `python tests/test_offline.py`, `python tests/test_backtest.py none`, `python tests/test_backtest.py over` |

## Troubleshooting
| Problem | Fix |
|---|---|
| `STOPPED: the history site stopped answering` | Run it again in an hour; it resumes |
| `STOPPED: no futures prices came back` | ESPN is down. Run it again later |
| `STOPPED: missing games_N.csv` | Upload that file to the main folder of the repo |
| `backtest` isn't in the mode list | Upgrade step 2 |
| `Save results` fails (403) | Settings → Actions → General → Workflow permissions → Read and write |
| Anything else | Send Claude the last 15 lines of the red step |

Data: [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/), ESPN, The Odds API, nflverse, sportsdataverse, MLB Stats API. Personal research, not financial advice.
