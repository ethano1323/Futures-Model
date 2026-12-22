"""Pull past futures prices from Sports Odds History (Covers) into a cache. Resumable: finished pages are never pulled twice.
The cache stays in GitHub's Actions cache and is not committed. Credit: https://www.covers.com/sportsoddshistory/"""
import gzip, json, os, re, sys, time
from datetime import date, timedelta

import pandas as pd

from common import ROOT, Fetch, current_season, parse_tables

CACHE = os.environ.get("FE_CACHE") or os.path.join(ROOT, "data", "cache")
BASE = "https://www.covers.com/sportsoddshistory/"
# league, market type, page, fixed parameters, first season (ending year for NBA/NHL/CBB)
PAGES = [
    ("NBA", "title", "nba-main", "sa=nba&a=finals", 2009), ("NBA", "conference", "nba-main", "sa=nba&a=east", 2009),
    ("NBA", "conference", "nba-main", "sa=nba&a=west", 2009), ("NBA", "division", "nba-div", "sa=nba&a=div", 2009),
    ("NHL", "title", "nhl-main", "sa=nhl&a=sc", 2010), ("NHL", "conference", "nhl-main", "sa=nhl&a=east", 2010),
    ("NHL", "conference", "nhl-main", "sa=nhl&a=west", 2010), ("NHL", "division", "nhl-div", "sa=nhl&a=div", 2010),
    ("NFL", "title", "nfl-reg", "sa=nfl&a=sb&p=reg", 2008), ("NFL", "conference", "nfl-reg", "sa=nfl&a=afc&p=reg", 2008),
    ("NFL", "conference", "nfl-reg", "sa=nfl&a=nfc&p=reg", 2008), ("NFL", "division", "nfl-division-reg", "sa=nfl&a=dv&p=reg", 2009),
    ("MLB", "title", "mlb-main", "sa=mlb&a=ws", 2008), ("MLB", "conference", "mlb-main", "sa=mlb&a=al", 2008),
    ("MLB", "conference", "mlb-main", "sa=mlb&a=nl", 2008), ("MLB", "division", "mlb-div", "sa=mlb&a=div", 2008),
    ("CFB", "title", "cfb-main", "sa=cfb&a=nc", 2009), ("CFB", "conference", "cfb-div", "sa=cfb&a=div&p=pre", 2008),
    ("CBB", "title", "cbb-main", "sa=cbb&a=nc", 2009), ("CBB", "conference", "cbb-div", "sa=cbb&a=reg", 2013),
]
SPLIT = ("NBA", "NHL", "CBB")
MONTH = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
FIXED = {"NBA": (2, 15), "NHL": (1, 30), "MLB": (7, 14)}   # All-Star break


def jobs():
    for lg, kind, page, q, first in PAGES:
        for s in range(first, current_season(lg)):
            y = f"{s-1}-{s}" if lg in SPLIT else str(s)
            yield f"{lg}|{kind}|{q}|{s}", f"{BASE}{page}/?y={y}&{q}"


def path():
    return os.path.join(CACHE, "history.json.gz")


def load():
    if not os.path.exists(path()):
        return {}
    with gzip.open(path(), "rt", encoding="utf-8") as f:
        return json.load(f)


def save(c):
    os.makedirs(CACHE, exist_ok=True)
    tmp = path() + ".tmp"
    with gzip.open(tmp, "wt", encoding="utf-8") as f:
        json.dump(c, f)
    os.replace(tmp, path())


def pull():
    c, fx = load(), Fetch(delay=float(os.environ.get("FE_DELAY", "1.5")))
    todo = [(k, u) for k, u in jobs() if k not in c]
    print(f"{len(c)} pages already saved, {len(todo)} to pull", flush=True)
    bad, t0 = 0, time.time()
    for i, (k, u) in enumerate(todo, 1):
        st, r = fx.get(u)
        if r is None:
            if st == 404:
                c[k] = []
                continue
            bad += 1
            print(f"  failed (HTTP {st}): {u}", flush=True)
            if bad >= 8:
                save(c)
                sys.exit("STOPPED: the history site stopped answering. Progress is saved; run the workflow again in an hour.")
            continue
        bad = 0
        if re.search(r"scheduled maintenance", r.text, re.I):
            save(c)
            sys.exit("STOPPED: the history site is down for maintenance. Progress is saved; run the workflow again later.")
        c[k] = [dict(title=t["title"], aligned=t["aligned"], cols=t["columns"], won=t["won"], rows=[[n, {str(a): b for a, b in p.items()}] for n, p in t["rows"]])
                for t in parse_tables(r.text)]
        if i % 20 == 0:
            save(c)
            print(f"  {i}/{len(todo)} pages, {(time.time()-t0)/60:.0f} min", flush=True)
    save(c)
    miss = sum(k not in c for k, _ in jobs())
    print(f"History pull complete: {len(c)} pages" + (f", {miss} still missing" if miss else ""))
    return c


def dates(lg, season, cols, weeks):
    """Calendar date for each column label, walking forward through the season. None if it can't be placed."""
    out, yr, prev = [], None, None
    for _, _, label, _ in cols:
        t, d = label.lower().strip(), None
        m = re.match(r"([a-z]{3})[a-z]*\.? (\d{1,2})$", t)
        w = re.match(r"(?:wk|week) ?(\d+)$", t)
        if m and m.group(1) in MONTH:
            mo, dy = MONTH[m.group(1)], int(m.group(2))
            if yr is None:
                yr = season - 1 if lg in SPLIT or (lg == "MLB" and mo >= 10) else season
            if prev:
                yr = prev.year + (mo < prev.month - 1)
            try:
                d = date(yr, mo, dy)
            except ValueError:
                d = None
        elif w:
            d = weeks.get((lg, season, int(w.group(1))))
        elif "star" in t or "4 nations" in t or "olympic" in t:
            if lg in FIXED:
                d = date(season, *FIXED[lg])
        elif "conf" in t and "champ" in t and prev and lg == "CFB":
            d = prev + timedelta(days=7)
        if d and prev and d < prev:
            d = None
        out.append(d)
        prev = d or prev
    return out


def week_starts(games):
    """'Prior to week N' = the first game date of that week."""
    g = games[(games.league.isin(["NFL", "CFB"])) & (games.post == 0)]
    return {(lg, int(s), int(w)): x.date() for (lg, s, w), x in g.groupby(["league", "season", "week"]).date.min().items()}


def table(c, games):
    """Long table of regular-season prices plus the last preseason price. Also returns problem counts."""
    weeks, out, note = week_starts(games), [], dict(tables=0, misaligned=0, no_winner=0, undated=0)
    for k, tabs in c.items():
        lg, kind, q, s = k.split("|")
        s = int(s)
        for ti, t in enumerate(tabs):
            note["tables"] += 1
            if not t["aligned"]:
                note["misaligned"] += 1
                continue
            if not any(t["won"]):
                note["no_winner"] += 1
                continue
            d = dates(lg, s, t["cols"], weeks)
            pre = [i for i, x in enumerate(t["cols"]) if x[3] == "preseason" and d[i]]
            use = pre[-1:] + [i for i, x in enumerate(t["cols"]) if x[3] == "in-season"]
            for n, i in enumerate(use):
                if d[i] is None:
                    note["undated"] += 1
                    continue
                col = str(t["cols"][i][0])
                for (name, p), won in zip(t["rows"], t["won"]):
                    if col in p:
                        out.append((lg, kind, s, f"{lg}|{kind}|{q}|{s}|{ti}", t["title"], n, d[i], name, p[col], int(won)))
    df = pd.DataFrame(out, columns=["league", "kind", "season", "market", "title", "snap", "date", "team", "price", "won"])
    df["date"] = pd.to_datetime(df.date)
    return df, note


if __name__ == "__main__":
    from ratings import read_games
    print(f"{len(read_games()):,} past games found")   # stop now, not after the long pull
    pull()
