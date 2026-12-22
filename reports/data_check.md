# Futures-Edge: Phase 0 data check

Run: 2026-12-22 02:43 UTC

## 1. Verdict by league and market

**LIVE** = priced automatically. **FAIR PRICE** = no free feed, so the model shows a "bet at X or better" price for you to compare.

| League | Title | Conference | Division | Make/miss playoffs | Win total | Reach a round | Best in-season price history |
|---|---|---|---|---|---|---|---|
| NBA | LIVE | LIVE | LIVE | FAIR PRICE | FAIR PRICE | FAIR PRICE | 7 dates a season, 42 seasons listed (`nba-main?a=finals&sa=nba`) |
| NHL | LIVE | LIVE | LIVE | FAIR PRICE | FAIR PRICE | FAIR PRICE | 6 dates a season, 42 seasons listed (`nhl-main?a=sc&sa=nhl`) |
| CBB | LIVE | LIVE | FAIR PRICE | FAIR PRICE | FAIR PRICE | LIVE | 4 dates a season, 50 seasons listed (`cbb-main?a=nc&sa=cbb`) |
| MLB | LIVE | FAIR PRICE | FAIR PRICE | FAIR PRICE | FAIR PRICE | FAIR PRICE | 6 dates a season, 42 seasons listed (`mlb-main?a=ws&sa=mlb`) |
| NFL | LIVE | FAIR PRICE | LIVE | LIVE | FAIR PRICE | FAIR PRICE | 18 dates a season, 34 seasons listed (`nfl-reg?a=afc&p=pre&sa=nfl`) |
| CFB | LIVE | FAIR PRICE | FAIR PRICE | FAIR PRICE | FAIR PRICE | LIVE | 13 dates a season, 18 seasons listed (`cfb-div?a=div&p=pre&sa=cfb`) |

## 2. Live futures from ESPN (one book)

Hold = the book's margin on the whole market. Lower is better for you.

| League | Season | Market type | Markets | Prices | Median hold | Book |
|---|---|---|---|---|---|---|
| NBA | 2027 | award/player | 1 | 20 | 16% | DraftKings |
| NBA | 2027 | conference | 2 | 30 | 19% | DraftKings |
| NBA | 2027 | division | 6 | 29 | 10% | DraftKings |
| NBA | 2027 | title | 1 | 30 | 22% | DraftKings |
| NHL | 2027 | award/player | 2 | 108 | 43% | DraftKings |
| NHL | 2027 | conference | 2 | 32 | 19% | DraftKings |
| NHL | 2027 | division | 4 | 31 | 9% | DraftKings |
| NHL | 2027 | title | 1 | 32 | 23% | DraftKings |
| CBB | 2027 | award/player | 1 | 69 | 30% | DraftKings |
| CBB | 2027 | conference | 11 | 146 | 18% | DraftKings |
| CBB | 2027 | reach a round | 1 | 102 |  | DraftKings |
| CBB | 2027 | title | 1 | 103 | 40% | DraftKings |
| MLB | 2027 | award/player | 4 | 195 | 68% | DraftKings |
| MLB | 2027 | title | 1 | 30 | 28% | DraftKings |
| NFL | 2026 | award/player | 7 | 57 | 11% | DraftKings |
| NFL | 2026 | division | 4 | 10 | 6% | DraftKings |
| NFL | 2026 | make/miss playoffs | 1 | 13 |  | DraftKings |
| NFL | 2026 | other | 2 | 9 |  | DraftKings |
| NFL | 2026 | title | 3 | 42 | 16% | DraftKings |
| CFB | 2026 | reach a round | 1 | 8 |  | DraftKings |
| CFB | 2026 | title | 1 | 8 | 10% | DraftKings |

## 3. Title odds from your Odds API key

- No ODDS_API_KEY secret found, so title odds from other books were skipped.

## 4. Price history (Sports Odds History, covers.com)

| League | Page | Seasons listed | Sample | Preseason dates | In-season dates | Playoff dates | Teams | Older seasons that parse |
|---|---|---|---|---|---|---|---|---|
| NBA | `nba-playoffs-series?` | 43 (0000 to 2026) | 2026 | 0 (+2 unlabelled) | 0 | 0 | 15 |  |
| NBA | `nba-main?a=finals&sa=nba` | 42 (1984-1985 to 2025-2026) | 2025-2026 | 5 | 7 | 4 | 30 | 7 of 7, back to 2013-2014 |
| NBA | `nba-main?a=east&sa=nba` | 18 (2008-2009 to 2025-2026) | 2025-2026 | 5 | 7 | 3 | 15 | 7 of 7, back to 2013-2014 |
| NBA | `nba-main?a=west&sa=nba` | 17 (2008-2009 to 2025-2026) | 2025-2026 | 5 | 7 | 3 | 15 | 1 of 1, back to 2025-2026 |
| NBA | `nba-div?a=div&sa=nba` | 18 (2008-2009 to 2025-2026) | 2025-2026 | 5 | 7 | 0 | 5 | 1 of 1, back to 2025-2026 |
| NBA | `nba-win?sa=nba&t=win` | 32 | not a price table | | | | | |
| NBA | `nba-win?sa=nba&t=post` | 12 (2014-2015 to 2025-2026) | 2025-2026 | 0 (+2 unlabelled) | 0 | 0 | 30 |  |
| NBA | `nba-win?sa=nba&t=nbarec` | 6 | not a price table | | | | | |
| NBA | `nba-win?sa=nba&t=seed` | 4 (2022-2023 to 2025-2026) | 2025-2026 | 0 (+2 unlabelled) | 0 | 0 | 30 |  |
| NBA | `nba-main?a=west&p=pre&sa=nba` | 1 (2011-2012 to 2011-2012) | 2011-2012 | 1 | 4 | 3 | 15 | 1 of 1, back to 2011-2012 |
| NBA | `nba-awd?a=nbamvp&sa=nba` | 20 (2006-2007 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 57 |  |
| NBA | `nba-awd?a=nbaroy&sa=nba` | 21 (2003-2004 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 35 |  |
| NBA | `nba-awd?a=nbadpoy&sa=nba` | 12 (2014-2015 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 43 |  |
| NBA | `nba-awd?a=nba6th&sa=nba` | 9 (2017-2018 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 58 |  |
| NBA | `nba-awd?a=nbamip&sa=nba` | 9 (2017-2018 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 81 |  |
| NBA | `nba-awd?a=nba1st&sa=nba` | 10 (2016-2017 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 49 |  |
| NBA | `nba-awd?a=nbacoy&sa=nba` | 12 (2014-2015 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 30 |  |
| NBA | `nba-awd?a=fmvp&sa=nba` | 25 (1987-1988 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 15 |  |
| NBA | `nba-awd?a=score&sa=nba` | 20 (2006-2007 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 38 |  |
| NBA | `nba-awd?a=reb&sa=nba` | 18 (2006-2007 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 39 |  |
| NBA | `nba-awd?a=assist&sa=nba` | 18 (2006-2007 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 37 |  |
| NBA | `nba-awd?a=blocks&sa=nba` | 11 (2015-2016 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 29 |  |
| NBA | `nba-awd?a=nba3pt&sa=nba` | 7 (2019-2020 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 41 |  |
| NBA | `nba-awd?a=steals&sa=nba` | 11 (2015-2016 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 38 |  |
| NBA | `nba-awd?a=asmvp&sa=nba` | 22 (1987-1988 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 24 |  |
| NBA | `nba-awd?a=skills&sa=nba` | 21 (2005-2006 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 4 |  |
| NBA | `nba-awd?a=3pt&sa=nba` | 32 (1987-1988 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 8 |  |
| NBA | `nba-awd?a=dunk&sa=nba` | 22 (2004-2005 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 4 |  |
| NHL | `nhl-playoffs-series?` | 42 (0000 to 2026) | 2026 | 0 (+2 unlabelled) | 0 | 0 | 15 |  |
| NHL | `nhl-main?a=sc&sa=nhl` | 42 (1984-1985 to 2025-2026) | 2025-2026 | 2 | 6 | 4 | 32 | 7 of 7, back to 2013-2014 |
| NHL | `nhl-main?a=east&sa=nhl` | 17 (2009-2010 to 2025-2026) | 2025-2026 | 2 | 6 | 3 | 16 | 7 of 7, back to 2013-2014 |
| NHL | `nhl-main?a=west&sa=nhl` | 16 (2009-2010 to 2025-2026) | 2025-2026 | 2 | 6 | 3 | 16 | 7 of 7, back to 2013-2014 |
| NHL | `nhl-div?a=div&sa=nhl` | 17 (2009-2010 to 2025-2026) | 2025-2026 | 2 | 6 | 0 | 8 | 6 of 6, back to 2015-2016 |
| NHL | `nhl-win?sa=nhl&t=pts` | 16 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+3 unlabelled) | 0 | 0 | 32 |  |
| NHL | `nhl-win?sa=nhl&t=mlpts` | 8 (2017-2018 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 32 |  |
| NHL | `nhl-win?sa=nhl&t=post` | 12 (2014-2015 to 2025-2026) | 2025-2026 | 0 (+2 unlabelled) | 0 | 0 | 32 |  |
| NHL | `nhl-win?sa=nhl&t=pres` | 1 | not a price table | | | | | |
| NHL | `nhl-main?a=west&p=pre&sa=nhl` | 1 (2011-2012 to 2011-2012) | 2011-2012 | 1 | 4 | 3 | 15 | 1 of 1, back to 2011-2012 |
| NHL | `nhl-awd?a=goal&o=r&sa=nhl` | 16 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 79 |  |
| NHL | `nhl-awd?a=points&o=r&sa=nhl` | 16 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 88 |  |
| NHL | `nhl-awd?a=hart&o=r&sa=nhl` | 16 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 99 |  |
| NHL | `nhl-awd?a=calder&o=r&sa=nhl` | 14 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 55 |  |
| NHL | `nhl-awd?a=vezina&o=r&sa=nhl` | 16 (2010-2011 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 64 |  |
| NHL | `nhl-awd?a=norris&o=r&sa=nhl` | 14 (2012-2013 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 75 |  |
| NHL | `nhl-awd?a=selke&o=r&sa=nhl` | 3 (2023-2024 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 35 |  |
| NHL | `nhl-awd?a=nhlcoy&o=r&sa=nhl` | 7 (2019-2020 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 32 |  |
| NHL | `nhl-awd?a=conn&o=r&sa=nhl` | 13 (2013-2014 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 19 |  |
| CBB | `cbb-main?a=nc&sa=cbb` | 50 (1975-1976 to 2025-2026) | 2025-2026 | 4 | 4 | 6 | 110 | 7 of 7, back to 2013-2014 |
| CBB | `cbb-div?a=reg&sa=cbb` | 14 (2012-2013 to 2025-2026) | 2025-2026 | 2 | 3 | 0 | 18 | 2 of 7, back to 2023-2024 |
| CBB | `cbb-div?a=ct&sa=cbb` | 17 (2009-2010 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 18 |  |
| CBB | `cbb-div?a=tour&sa=cbb` | 17 (2009-2010 to 2025-2026) | 2025-2026 | 0 | 0 | 4 | 18 | 6 of 7, back to 2013-2014 |
| CBB | `cbb-win?sa=cbb&t=win` | 10 | not a price table | | | | | |
| CBB | `cbb-awd?a=wooden&sa=cbb` | 7 (2019-2020 to 2025-2026) | 2025-2026 | 0 (+1 unlabelled) | 0 | 0 | 74 |  |
| CBB | `cbb-main?a=mop&sa=cbb` | 8 (2017-2018 to 2025-2026) | 2025-2026 | 0 | 0 | 4 | 100 | 4 of 4, back to 2018-2019 |
| CBB | `cbb-awd?a=mopy&sa=cbb` | 1 | not a price table | | | | | |
| CBB | `cbb-awd?a=cbbpoy&sa=cbb` | 4 | not a price table | | | | | |
| CBB | `cbb-div?a=reg&p=pre&sa=cbb` | 3 (2009-2010 to 2011-2012) | 2011-2012 | 1 | 0 | 0 | 13 |  |
| MLB | `mlb-playoffs-series?` | 42 (0000 to 2026) | 2026 | 0 (+2 unlabelled) | 0 | 0 | 11 |  |
| MLB | `mlb-main?a=ws&sa=mlb` | 42 (1985 to 2026) | 2026 | 4 | 6 | 4 | 30 | 7 of 7, back to 2014 |
| MLB | `mlb-main?a=al&sa=mlb` | 34 (1990 to 2026) | 2026 | 4 | 6 | 3 | 15 | 3 of 3, back to 2022 |
| MLB | `mlb-main?a=nl&sa=mlb` | 34 (1990 to 2026) | 2026 | 4 | 6 | 3 | 15 | 1 of 1, back to 2026 |
| MLB | `mlb-div?a=div&sa=mlb` | 19 (2008 to 2026) | 2026 | 3 | 6 | 0 | 5 | 1 of 1, back to 2026 |
| MLB | `mlb-win?sa=mlb&t=win` | 37 (1990 to 2026) | 2026 | 0 (+3 unlabelled) | 0 | 0 | 30 |  |
| MLB | `mlb-win?sa=mlb&t=post` | 10 | not a price table | | | | | |
| MLB | `mlb-win?sa=mlb&t=mlbrec` | 10 | not a price table | | | | | |
| MLB | `mlb-win?sa=mlb&t=prop` | 13 | not a price table | | | | | |
| MLB | `mlb-awd?a=almvp&sa=mlb` | 18 (1987 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 72 |  |
| MLB | `mlb-awd?a=nlmvp&sa=mlb` | 18 (1987 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 69 |  |
| MLB | `mlb-awd?a=alcy&sa=mlb` | 17 (2010 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 48 |  |
| MLB | `mlb-awd?a=nlcy&sa=mlb` | 17 (2010 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 51 |  |
| MLB | `mlb-awd?a=alroy&sa=mlb` | 10 (2016 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 37 |  |
| MLB | `mlb-awd?a=nlroy&sa=mlb` | 10 (2016 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 37 |  |
| MLB | `mlb-awd?a=almoy&sa=mlb` | 6 (2021 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 15 |  |
| MLB | `mlb-awd?a=nlmoy&sa=mlb` | 6 (2021 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 15 |  |
| MLB | `mlb-awd?a=wsmvp&sa=mlb` | 27 (1988 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 46 |  |
| MLB | `mlb-awd?a=hr&sa=mlb` | 18 (2009 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 136 |  |
| MLB | `mlb-awd?a=hits&sa=mlb` | 13 (2014 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 94 |  |
| MLB | `mlb-awd?a=rbi&sa=mlb` | 13 (2014 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 93 |  |
| MLB | `mlb-awd?a=runs&sa=mlb` | 7 (2020 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 69 |  |
| MLB | `mlb-awd?a=batavg&sa=mlb` | 6 | not a price table | | | | | |
| MLB | `mlb-awd?a=stbase&sa=mlb` | 6 (2021 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 48 |  |
| MLB | `mlb-awd?a=hrd&sa=mlb` | 25 (2001 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 8 |  |
| MLB | `mlb-awd?a=wins&sa=mlb` | 17 (2010 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 93 |  |
| MLB | `mlb-awd?a=era&sa=mlb` | 13 | not a price table | | | | | |
| MLB | `mlb-awd?a=strike&sa=mlb` | 13 (2014 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 66 |  |
| MLB | `mlb-awd?a=saves&sa=mlb` | 13 (2014 to 2026) | 2026 | 0 (+1 unlabelled) | 0 | 0 | 38 |  |
| NFL | `nfl-main?a=sb&p=pre&sa=nfl` | 25 (2001 to 2025) | 2025 | 7 | 0 | 0 | 32 |  |
| NFL | `nfl-post?a=sb&p=pre&sa=nfl` | 25 (2001 to 2025) | 2025 | 0 | 0 | 4 | 14 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=sb&p=pre&sa=nfl` | 25 (2001 to 2025) | 2025 | 0 | 18 | 0 | 32 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=sb&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 18 | 0 | 32 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=sb&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 0 | 4 | 14 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=sb&p=pla&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 0 | 4 | 14 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=sb&p=pla&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 18 | 0 | 32 | 1 of 1, back to 2025 |
| NFL | `nfl-main?a=afc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 7 | 0 | 0 | 16 |  |
| NFL | `nfl-post?a=afc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 0 | 0 | 3 | 7 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=afc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 0 | 18 | 0 | 16 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=afc&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 18 | 0 | 16 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=afc&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 0 | 3 | 7 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=sb&p=pla&sa=afc` | 1 | not a price table | | | | | |
| NFL | `nfl-main?a=nfc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 7 | 0 | 0 | 16 |  |
| NFL | `nfl-post?a=nfc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 0 | 0 | 3 | 7 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=nfc&p=pre&sa=nfl` | 34 (1970 to 2025) | 2025 | 0 | 18 | 0 | 16 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=nfc&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 18 | 0 | 16 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=nfc&p=reg&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 0 | 3 | 7 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=nfc&p=pla&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 0 | 3 | 7 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=nfc&p=pla&sa=nfl` | 18 (2008 to 2025) | 2025 | 0 | 18 | 0 | 16 | 1 of 1, back to 2025 |
| NFL | `nfl-division?a=dv&p=pre&sa=nfl` | 25 (2001 to 2025) | 2025 | 6 | 0 | 0 | 4 |  |
| NFL | `nfl-division-reg?a=dv&p=reg&sa=nfl` | 17 (2009 to 2025) | 2025 | 0 | 17 | 0 | 4 | 1 of 1, back to 2025 |
| NFL | `nfl-division?a=exact&p=reg&sa=nfl` | 8 (2018 to 2025) | 2025 | 0 (+4 unlabelled) | 0 | 0 | 4 |  |
| NFL | `nfl-win?sa=nfl&t=win` | 36 (1989 to 2025) | 2025 | 0 (+2 unlabelled) | 0 | 0 | 32 |  |
| NFL | `nfl-win?sa=nfl&t=post` | 17 (2009 to 2025) | 2025 | 0 (+2 unlabelled) | 0 | 0 | 32 |  |
| NFL | `nfl-win?sa=nfl&t=bwrec` | 11 (2015 to 2025) | 2025 | 0 (+2 unlabelled) | 0 | 0 | 32 |  |
| NFL | `nfl-win?sa=nfl&t=prop` | 12 | not a price table | | | | | |
| NFL | `nfl-post?a=afc&p=pla&sa=nfl` | 17 (2008 to 2024) | 2024 | 0 | 0 | 3 | 7 | 1 of 1, back to 2024 |
| NFL | `nfl-reg?a=afc&p=pla&sa=nfl` | 17 (2008 to 2024) | 2024 | 0 | 18 | 0 | 16 | 1 of 1, back to 2024 |
| NFL | `nfl-division?a=exact&sa=nfl` | 4 (2014 to 2017) | 2017 | 0 (+4 unlabelled) | 0 | 0 | 4 |  |
| NFL | `nfl-win?a=dv&sa=nfl&t=win` | 1 | not a price table | | | | | |
| NFL | `nfl-main?a=sb&sa=nfl` | 28 (1971 to 2000) | 2000 | 1 | 0 | 3 | 31 | 1 of 1, back to 2000 |
| NFL | `nfl-main?a=apmvp&p=pre&sa=nfl` | 5 (2021 to 2025) | 2025 | 7 | 0 | 0 | 100 |  |
| NFL | `nfl-post?a=apmvp&p=pre&sa=nfl` | 5 | not a price table | | | | | |
| NFL | `nfl-reg?a=apmvp&p=pre&sa=nfl` | 5 (2021 to 2025) | 2025 | 0 | 18 | 0 | 101 | 1 of 1, back to 2025 |
| NFL | `nfl-reg?a=apmvp&p=reg&sa=nfl` | 5 (2021 to 2025) | 2025 | 0 | 18 | 0 | 101 | 1 of 1, back to 2025 |
| NFL | `nfl-post?a=apmvp&p=reg&sa=nfl` | 5 | not a price table | | | | | |
| CFB | `cfb-main?a=nc&sa=cfb` | 17 (2009 to 2025) | 2025 | 4 | 12 | 5 | 121 | 7 of 7, back to 2013 |
| CFB | `cfb-win?sa=cfb&t=post` | 12 (2014 to 2025) | 2025 | 0 (+2 unlabelled) | 0 | 0 | 118 |  |
| CFB | `cfb-div?a=div&p=pre&sa=cfb` | 18 (2008 to 2025) | 2025 | 3 | 13 | 0 | 18 | 2 of 7, back to 2023 |
| CFB | `cfb-main?a=heis&sa=cfb` | 17 (2009 to 2025) | 2025 | 4 | 12 | 2 | 83 | 7 of 7, back to 2013 |
| CFB | `cfb-win?sa=cfb&t=win` | 20 (2005 to 2025) | 2025 | 0 (+2 unlabelled) | 0 | 0 | 136 |  |
| CFB | `cfb-main?a=nc&p=pre&sa=cfb` | 8 (2001 to 2008) | 2008 | 1 | 0 | 0 | 48 |  |

## 5. Past game lines (ESPN sample)

Share of sampled games with a usable line. These build the market's own team ratings.

| League | By season |
|---|---|
| NBA | 2026: 0/0 · 2024: 0/0 · 2022: 0/0 · 2020: 0/0 |
| NHL | 2026: 0/0 · 2024: 0/0 · 2022: 0/0 · 2020: 0/0 |
| CBB | 2026: 0/0 · 2024: 0/0 · 2022: 0/0 · 2020: 0/0 |
| MLB | 2026: 0/0 · 2024: 0/0 · 2022: 0/0 · 2020: 0/0 |
| NFL | 2025: 0/0 · 2023: 0/0 · 2021: 0/0 · 2019: 0/0 |
| CFB | 2025: 0/0 · 2023: 0/0 · 2021: 0/0 · 2019: 0/0 |

## 6. Team stats

| League | Source | Status |
|---|---|---|
| NFL | Play-by-play with EPA | ✅ |
| NFL | Schedule + closing lines since 1999 | ✅ |
| CFB | Play-by-play with EPA | ✅ |
| NBA | Team box scores | ✅ |
| CBB | Team box scores | ✅ |
| NHL | Play-by-play (for xG) | ✅ |
| MLB | Official schedule + results | ✅ |

## 7. Injuries (ESPN)

| League | Players listed | With an expected return date |
|---|---|---|
| NBA | 112 | 112 (100%) |
| NHL | 96 | 96 (100%) |
| CBB | 0 | no feed |
| MLB | 147 | 147 (100%) |
| NFL | 800 | 215 (27%) |
| CFB | 3 | 0 (0%) |

## 8. Table samples (so Claude can confirm the dates line up)

**NBA** `nba-main?a=finals&sa=nba` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... 
Team | Jun 22 | Jun 29 | Jul 10 | Sep 24 | Oct 21 | Nov 1 | Dec 1 | Jan 1 | Feb 1 | All-Star Break | Mar 1 | Apr 1 | Round 1 | Conf Semis | Conf Finals | Finals | Result
New York Knicks | +700 | +950 | +800 | +750 | +900 | +1100 | +1400 | +1200 | +1400 | +1400 | +1700 | +1600 | +2200 | +900 | +550 | +160 | ** WINNER **
```
**NBA** `nba-main?a=east&sa=nba` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Result
Team | Jun 22 | Jun 29 | Jul 10 | Sep 24 | Oct 21 | Nov 1 | Dec 1 | Jan 1 | Feb 1 | All-Star Break | Mar 1 | Apr 1 | Round 1 | Conf Semis | Conf Finals | Result
New York Knicks | +300 | +310 | +300 | +260 | +250 | +325 | +425 | +250 | +350 | +350 | +400 | +425 | +600 | +150 | -260 | ** WINNER **
```
**NHL** `nhl-main?a=sc&sa=nhl` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Result
Team | Jun 17 | Oct 7 | Nov 1 | Dec 1 | Jan 1 | All-Star Break | Mar 1 | Apr 1 | Round 1 | Conf Semis | Conf Finals | Stanley Cup | Result
Carolina Hurricanes | +900 | +850 | +825 | +800 | +850 | +750 | +550 | +550 | +500 | +275 | +175 | -150 | ** WINNER **
```
**NHL** `nhl-main?a=east&sa=nhl` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Result
Team | Jun 17 | Oct 7 | Nov 1 | Dec 1 | Jan 1 | All-Star Break | Mar 1 | Apr 1 | Round 1 | Conf Semis | Conf Finals | Result
Carolina Hurricanes | +400 | +400 | +375 | +360 | +360 | +270 | +230 | +240 | +240 | +110 | -260 | ** WINNER **
```
**CBB** `cbb-main?a=nc&sa=cbb` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Tournament, prior to... | Tournament, prior to... | Tournament, prior to... | Tournament, prior to... | Tournament, prior to... | Tournament, prior to... | Result
Team | Apr 7 | Jul 1 | Oct 6 | Nov 3 | Dec 1 | Jan 1 | Feb 1 | Mar 1 | Round 1 | Round of 32 | Sweet 16 | Elite 8 | Final 4 | Natl Champ | Result
Michigan | +2500 | +1500 | +1400 | +1600 | +700 | +350 | +450 | +325 | +350 | +375 | +325 | +310 | +165 | -325 | ** WINNER **
```
**CBB** `cbb-div?a=reg&sa=cbb` 2025-2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular Season, as of... | Regular Season, as of... | Regular Season, as of... | Result
Team | Apr 7 | Jul 1 | Oct 6 | Nov 3 | Dec 1 | Jan 1 | Feb 1 | Result
Duke |  |  | +150 | +150 | +105 | -115 | -750 | ** WINNER **
```
**MLB** `mlb-main?a=ws&sa=mlb` 2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Result
Team | Nov 1 | Dec 19 | Feb 10 | Mar 25 | May 1 | Jun 1 | Jul 1 | All-Star Break | Aug 1 | Sep 1 | Wild Card Series | Divisional Series | League Champ Series | World Series | Result
Milwaukee Brewers | +2000 | +2500 | +3000 | +3000 | +3000 | +1800 | +1100 | +1000 | +900 | +800 | +550 | +475 | +280 | -180 | ** WINNER **
```
**MLB** `mlb-main?a=al&sa=mlb` 2026 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Playoffs, prior to... | Playoffs, prior to... | Playoffs, prior to... | Result
Team | Nov 1 | Dec 19 | Feb 10 | Mar 25 | May 1 | Jun 1 | Jul 1 | All-Star Break | Aug 1 | Sep 1 | Wild Card Series | Divisional Series | League Champ Series | Result
Tampa Bay Rays | +2000 | +2500 | +4000 | +4000 | +2500 | +700 | +650 | +525 | +550 | +325 | +260 | +260 | -175 | ** WINNER **
```
**NFL** `nfl-reg?a=sb&p=pre&sa=nfl` 2025 · columns match data: yes
```
Team | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Reg
Team | Wk 1 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 | Wk 7 | Wk 8 | Wk 9 | Wk 10 | Wk 11 | Wk 12 | Wk 13 | Wk 14 | Wk 15 | Wk 16 | Wk 17 | Wk 18 | Result
Seattle Seahawks | +6000 | +8000 | +6600 | +6600 | +4000 | +5000 | +3500 | +2500 | +2500 | +1400 | +1000 | +1200 | +1100 | +850 | +750 | +700 | +600 | +550 | ** WINNER **
```
**NFL** `nfl-reg?a=sb&p=reg&sa=nfl` 2025 · columns match data: yes
```
Team | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Regular season, prior to... | Reg
Team | Wk 1 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 | Wk 7 | Wk 8 | Wk 9 | Wk 10 | Wk 11 | Wk 12 | Wk 13 | Wk 14 | Wk 15 | Wk 16 | Wk 17 | Wk 18 | Result
Seattle Seahawks | +6000 | +8000 | +6600 | +6600 | +4000 | +5000 | +3500 | +2500 | +2500 | +1400 | +1000 | +1200 | +1100 | +850 | +750 | +700 | +600 | +550 | ** WINNER **
```
**CFB** `cfb-main?a=nc&sa=cfb` 2025 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular 
Team | Jan 20 | Apr 11 | Jun 15 | Aug 23 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 | Wk 7 | Wk 8 | Wk 9 | Wk 10 | Wk 11 | Wk 12 | Wk 13 | Conf Champ | 1st Round | Quarter Finals | Semi Finals | Natl Champ | Result
Indiana | +10000 | +10000 | +10000 | +10000 | +10000 | +10000 | +10000 | +6000 | +4000 | +3000 | +900 | +900 | +700 | +500 | +550 | +500 | +400 | +275 | +325 | +130 | -300 | ** WINNER **
```
**CFB** `cfb-div?a=div&p=pre&sa=cfb` 2025 · columns match data: yes
```
Team | Preseason, as of... | Preseason, as of... | Preseason, as of... | Preseason, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular season, as of... | Regular 
Team | Jan 20 | Apr 11 | Jun 15 | Aug 23 | Wk 2 | Wk 3 | Wk 4 | Wk 5 | Wk 6 | Wk 7 | Wk 8 | Wk 9 | Wk 10 | Wk 11 | Wk 12 | Wk 13 | Conf Champ | Result
Indiana |  | +3000 | +4000 | +3500 | +3500 | +3000 | +3000 | +1200 | +1200 | +1000 | +200 | +200 | +175 | +150 | +150 | +150 | +155 | ** WINNER **
```

Price history: [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/). Not financial advice.
