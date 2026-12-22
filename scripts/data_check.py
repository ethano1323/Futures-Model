"""Phase 0: measure what free futures data exists for each league, then write reports/data_check.md."""
import os, random, re, sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from urllib.parse import parse_qs, urljoin, urlparse

from bs4 import BeautifulSoup

import archive
from common import LEAGUES, ROOT, SITE, SLOTS, Fetch, core_path, current_season, hold, now, parse_history, today_ct

COVERS = "https://www.covers.com/sportsoddshistory/"
MAX_PAGES = int(os.environ.get("FE_MAX_PAGES", "260"))
TEAM_FAMILIES = ["title", "conference", "division", "make/miss playoffs", "win total", "reach a round"]
REL = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download"


def sig(url):
    """Same page type across seasons: path + every parameter except the season."""
    u = urlparse(url)
    q = parse_qs(u.query, keep_blank_values=True)
    y = (q.pop("y", [""])[0])
    page = [p for p in u.path.split("/") if p][-1]
    return page + "?" + "&".join(f"{k}={v[0]}" for k, v in sorted(q.items())), y


def finished(lg, y):
    m = re.fullmatch(r"(\d{4})(?:-(\d{4}))?", y)
    if not m:
        return False
    end = int(m.group(2) or m.group(1))
    cur = current_season(lg)
    if lg == "MLB":
        return end < cur
    return end < cur if (m.group(2) or lg in ("NFL", "CFB")) else end < cur


def links(html, base):
    out = {}
    for a in BeautifulSoup(html, "html.parser").find_all("a", href=True):
        u = urljoin(base, a["href"].strip())
        if "sportsoddshistory" in u and "y=" in urlparse(u).query:
            out[u.split("#")[0]] = " ".join(a.get_text(" ").split())
    return out


def history(fx, lg):
    """-> (note, [dict(sig, seasons, first, last, sample info)])"""
    base = COVERS + LEAGUES[lg]["covers"] + "/"
    st, r = fx.get(base)
    if r is None:
        return f"index page failed (HTTP {st})", []
    by = defaultdict(dict)
    for u in links(r.text, base):
        s, y = sig(u)
        if finished(lg, y):
            by[s][y] = u
    out, queue, seen = [], list(by), set()
    while queue and fx.calls < MAX_PAGES:
        s = queue.pop(0)
        if s in seen:
            continue
        seen.add(s)
        years = sorted(by[s], reverse=True)
        res = None
        for y in years[:2]:                      # newest finished season that parses
            st, r = fx.get(by[s][y])
            if r is None:
                continue
            for u in links(r.text, by[s][y]):    # regular-season / playoff tabs live on the page itself
                s2, y2 = sig(u)
                if y2 == y and s2 not in by and re.search(r"-(reg|post)\?", s2):
                    for yy in years:
                        by[s2][yy] = re.sub(r"([?&]y=)[^&]*", r"\g<1>" + yy, u)
                    queue.insert(0, s2)
            res = parse_history(r.text)
            if res:
                res.update(season=y, url=by[s][y])
                break
        out.append(dict(sig=s, n=len(years), first=years[-1], last=years[0], res=res, years=by[s]))
    # Depth test: do older seasons of the in-season pages parse too?
    for o in out:
        r0 = o["res"]
        if not r0 or not any(p in ("in-season", "playoffs") for *_, p in r0["columns"]):
            continue
        ys = [y for y in sorted(o["years"], reverse=True) if y != r0["season"]]
        ok = 1
        snaps = [len(r0["columns"])]
        tested = 1
        for y in ys[1:12:2]:
            if fx.calls >= MAX_PAGES:
                break
            tested += 1
            st, r = fx.get(o["years"][y])
            p = parse_history(r.text) if r is not None else None
            if p and any(q in ("in-season", "playoffs") for *_, q in p["columns"]):
                ok += 1; snaps.append(len(p["columns"])); o["deep"] = y
        o.update(tested=tested, ok=ok, snaps=snaps)
    return "", out


def game_lines(fx, lg):
    """Share of past games with an ESPN line, by season. These lines give the market's own team ratings."""
    # ESPN rejects date ranges, so this samples one busy day per season.
    day = dict(CFB=(11, 5), NBA=(1, 5), NHL=(1, 5), CBB=(1, 5), MLB=(7, 5), NFL=(11, 6))[lg]
    cur, out = current_season(lg), {}
    for season in range(cur - 1, cur - 9, -2):
        d = date(season, day[0], 14)
        d += timedelta(days=(day[1] - d.weekday()) % 7)
        params = {"dates": f"{d:%Y%m%d}"}
        if lg in ("CFB", "CBB"):
            params.update(groups=80 if lg == "CFB" else 50, limit=300)
        _, js = fx.json(f"{SITE}/{LEAGUES[lg]['espn']}/scoreboard", params)
        ev = [e["id"] for e in (js or {}).get("events", []) if e.get("id")]
        random.Random(7).shuffle(ev)
        ev, ok = ev[:6], 0
        for e in ev:
            _, o = fx.json(f"{core_path(lg)}/events/{e}/competitions/{e}/odds")
            for it in (o or {}).get("items", []) or []:
                ml = [(it.get(k) or {}).get("moneyLine") for k in ("homeTeamOdds", "awayTeamOdds")]
                if (lg in ("NHL", "MLB") and all(ml)) or (lg not in ("NHL", "MLB") and it.get("spread") is not None):
                    ok += 1
                    break
        out[season] = (ok, len(ev))
    return out


def stats_sources(fx):
    c = {lg: current_season(lg) for lg in LEAGUES}
    src = [
        ("NFL", "Play-by-play with EPA", f"https://github.com/nflverse/nflverse-data/releases/download/pbp/play_by_play_{c['NFL']}.parquet"),
        ("NFL", "Schedule + closing lines since 1999", "https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv"),
        ("CFB", "Play-by-play with EPA", f"{REL}/cfbfastR_cfb_pbp/play_by_play_{c['CFB']}.parquet"),
        ("NBA", "Team box scores", f"{REL}/espn_nba_team_boxscores/team_box_{c['NBA']}.parquet"),
        ("CBB", "Team box scores", f"{REL}/espn_mens_college_basketball_team_boxscores/team_box_{c['CBB']}.parquet"),
        ("NHL", "Play-by-play (for xG)", f"{REL}/nhl_pbp_full/play_by_play_{c['NHL']}.parquet"),
        ("MLB", "Official schedule + results", f"https://statsapi.mlb.com/api/v1/schedule?sportId=1&date={c['MLB']-1}-07-15"),
    ]
    out = []
    for lg, what, url in src:
        st, r = fx.get(url, headers={"Range": "bytes=0-99"})
        out.append((lg, what, r is not None, st))
    return out


def snapshot_count(o):
    return Counter(p for *_, p in o["res"]["columns"]) if o["res"] else Counter()


def report(live, inj, odds_notes, hist, lines, stats):
    L = []
    w = L.append
    w("# Futures-Edge: Phase 0 data check\n")
    w(f"Run: {now():%Y-%m-%d %H:%M} UTC\n")

    fam = defaultdict(lambda: defaultdict(list))
    for r in live:
        if r["source"] == "espn":
            fam[r["league"]][r["family"]].append(r)
    books = defaultdict(set)
    for r in live:
        if r["source"] == "oddsapi":
            books[r["league"]].add(r["book"])

    w("## 1. Verdict by league and market\n")
    w("**LIVE** = priced automatically. **FAIR PRICE** = no free feed, so the model shows a \"bet at X or better\" price for you to compare.\n")
    w("| League | " + " | ".join(f.capitalize() for f in TEAM_FAMILIES) + " | Best in-season price history |")
    w("|" + "---|" * (len(TEAM_FAMILIES) + 2))
    for lg in LEAGUES:
        cells = []
        for f in TEAM_FAMILIES:
            has = bool(fam[lg].get(f)) or (f == "title" and books[lg])
            cells.append("LIVE" if has else "FAIR PRICE")
        ins = [o for o in hist[lg][1] if snapshot_count(o)["in-season"]]
        best = max(ins, key=lambda o: (snapshot_count(o)["in-season"], o["n"]), default=None)
        cells.append(f"{snapshot_count(best)['in-season']} dates a season, {best['n']} seasons listed (`{best['sig']}`)" if best else "none found")
        w(f"| {lg} | " + " | ".join(cells) + " |")

    w("\n## 2. Live futures from ESPN (one book)\n")
    w("Hold = the book's margin on the whole market. Lower is better for you.\n")
    w("| League | Season | Market type | Markets | Prices | Median hold | Book |\n|---|---|---|---|---|---|---|")
    for lg in LEAGUES:
        if not fam[lg]:
            w(f"| {lg} | {current_season(lg)} | none | 0 | 0 | | |")
        for f, rows in sorted(fam[lg].items()):
            m = defaultdict(list)
            for r in rows:
                m[(r["market_id"], r["book"])].append(int(r["price"]))
            h = ""
            if f in SLOTS:
                hs = sorted(hold(p, SLOTS[f]) for p in m.values())
                h = f"{hs[len(hs)//2]:.0%}"
            bk = ", ".join(sorted({r["book"] for r in rows}))
            w(f"| {lg} | {current_season(lg)} | {f} | {len(m)} | {len(rows)} | {h} | {bk} |")
    old = sorted({r["league"] for r in live if r["source"] == "espn" and "ESPN BET" in r["book"].upper()})
    if old:
        w(f"\n⚠️ {', '.join(old)}: prices are labelled ESPN BET, which suggests an old feed. The daily archive will show whether they still move.")

    w("\n## 3. Title odds from your Odds API key\n")
    L.extend(f"- {n}" for n in odds_notes)

    w("\n## 4. Price history (Sports Odds History, covers.com)\n")
    w("| League | Page | Seasons listed | Sample | Preseason dates | In-season dates | Playoff dates | Teams | Older seasons that parse |\n|---|---|---|---|---|---|---|---|---|")
    for lg in LEAGUES:
        note, pages = hist[lg]
        if note or not pages:
            w(f"| {lg} | ⚠️ {note or 'no season links found'} | | | | | | | |")
        for o in pages:
            c = snapshot_count(o)
            if not o["res"]:
                w(f"| {lg} | `{o['sig']}` | {o['n']} | not a price table | | | | | |")
                continue
            un = f" (+{c['unknown']} unlabelled)" if c["unknown"] else ""
            deep = f"{o['ok']} of {o['tested']}, back to {o.get('deep', o['res']['season'])}" if "ok" in o else ""
            w(f"| {lg} | `{o['sig']}` | {o['n']} ({o['first']} to {o['last']}) | {o['res']['season']} | {c['preseason']}{un} | {c['in-season']} | {c['playoffs']} | {len(o['res']['rows'])} | {deep} |")

    w("\n## 5. Past game lines (ESPN sample)\n")
    w("Share of sampled games with a usable line. These build the market's own team ratings.\n")
    w("| League | " + "By season |\n|---|---|")
    for lg in LEAGUES:
        w(f"| {lg} | " + " · ".join(f"{s}: {a}/{b}" for s, (a, b) in lines[lg].items()) + " |")

    w("\n## 6. Team stats\n")
    w("| League | Source | Status |\n|---|---|---|")
    for lg, what, ok, st in stats:
        w(f"| {lg} | {what} | {'✅' if ok else f'❌ HTTP {st}'} |")

    w("\n## 7. Injuries (ESPN)\n")
    w("| League | Players listed | With an expected return date |\n|---|---|---|")
    for lg in LEAGUES:
        li = [i for i in inj if i["league"] == lg]
        k = sum(bool(i["return_date"]) for i in li)
        w(f"| {lg} | {len(li)} | {f'{k} ({k/len(li):.0%})' if li else 'no feed'} |")

    w("\n## 8. Table samples (so Claude can confirm the dates line up)\n")
    for lg in LEAGUES:
        done = 0
        for o in hist[lg][1]:
            if o["res"] and snapshot_count(o)["in-season"] and done < 2:
                done += 1
                r = o["res"]
                w(f"**{lg}** `{o['sig']}` {r['season']} · columns match data: {'yes' if r['aligned'] else '**NO**'}\n```")
                for h in r["header"]:
                    w(" | ".join(h)[:400])
                w(" | ".join(r["sample"])[:400] + "\n```")
    w("\nPrice history: [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/). Not financial advice.")
    return "\n".join(L) + "\n"


def main():
    rows, inj, status, notes = archive.run(odds=True)
    fx = Fetch()
    print("Team stats..."); stats = stats_sources(fx)
    hist, lines = {}, {}
    for lg in LEAGUES:
        print(f"{lg}: past game lines..."); lines[lg] = game_lines(fx, lg)
    global MAX_PAGES
    total = MAX_PAGES
    for lg in LEAGUES:                           # one page budget per league, 1.5 s between pages
        cx = Fetch(delay=float(os.environ.get("FE_DELAY", "1.5")))
        MAX_PAGES = total // len(LEAGUES)
        hist[lg] = history(cx, lg)
        print(f"{lg}: price history, {cx.calls} pages read, {len(hist[lg][1])} page types {hist[lg][0]}")
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    with open(os.path.join(ROOT, "reports", "data_check.md"), "w", encoding="utf-8") as f:
        f.write(report(rows, inj, notes, hist, lines, stats))
    print("Wrote reports/data_check.md")


if __name__ == "__main__":
    main()
