# Futures-Edge: Phase 0 (data check + daily price archive), v0.1

Futures model for **NBA, NHL, CBB, MLB, NFL and CFB**. Phase 0 does two things:
1. **Data check (you run it once):** measures which futures prices, price history, game lines, team stats and injury data are really available for free, by league. The result decides what gets backtested.
2. **Daily archive (automatic):** saves every free futures price and injury list each morning. In-season futures history is the hardest data to find later, so this starts now.

No plays yet. See `PLAN.md` for the model design and rules.

## Setup (about 10 minutes)
1. **Repo:** GitHub → New repository → `Futures-Edge` → **Public** → Create.
2. **Upload:** unzip, then Add file → Upload files → drag in everything inside the folder → Commit.
3. **Workflow:** if `.github` didn't upload, Add file → Create new file → name it `.github/workflows/futures-data.yml` → paste the contents of `futures-data.yml` → Commit.
4. **Key:** Settings → Secrets and variables → Actions → New repository secret → name `ODDS_API_KEY` → paste the same key your NFL and CBB models use.
5. **Permission:** Settings → Actions → General → Workflow permissions → **Read and write** → Save.
6. **Run:** Actions → **Futures data** → Run workflow → mode `check` → Run. Allow 10-20 minutes.
7. **Read:** open `reports/data_check.md` and send the whole page to Claude.

After that there's nothing to do. The archive runs daily at about 8:23 AM Central (9:23 AM in daylight time).

## Credits
| Pull | When | Credits |
|---|---|---|
| Data check | Each time you run it | up to 6 |
| Title odds, every US book | Tuesdays | up to 6 (about 26 a month) |
| ESPN futures, injuries | Daily | 0 |

Shared with your NFL (~210 a month) and CBB (~248 a month) models, so the worst case is about 484-490 of 500. Title pulls stop at 60 credits left. Your CBB model pauses its own scheduled pulls below 40 left.

## Files
| File | Does |
|---|---|
| `scripts/common.py` | Leagues, web access, odds math, parsers |
| `scripts/archive.py` | Daily snapshot → `data/archive/YYYY/` |
| `scripts/data_check.py` | Phase 0 report → `reports/data_check.md` |
| `tests/test_offline.py` | Offline test on simulated feeds: `python tests/test_offline.py` |

Archive files are `.csv.gz` and open in Excel or Google Sheets after unzipping. Award markets are saved with ESPN player ids.

## Troubleshooting
| Problem | Fix |
|---|---|
| `STOPPED: no futures prices came back` | ESPN is down or blocking. Run it again in an hour |
| Section 3 says `did not answer (HTTP 401)` | The `ODDS_API_KEY` secret is mistyped |
| Section 4 says `index page failed` | The history site blocked GitHub. Send Claude the report anyway |
| `Save results` fails (403) | Setup step 5 |
| Anything else | Send Claude the last 15 lines of the red step |

Data: ESPN, The Odds API, [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/), nflverse, sportsdataverse, MLB Stats API. Personal research, not financial advice.
