"""Offline test on simulated feeds shaped like the real ones. Prices are fake. Run: python tests/test_offline.py"""
import json, os, re, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
os.environ.update(FE_NOW="2026-12-22T15:00:00+00:00", FE_DELAY="0", ODDS_API_KEY="x")
import archive, common, data_check  # noqa: E402

MARKETS = {
    "nba": [(2564, "NBA - Winner", 30, "teams"), (2566, "NBA - Eastern Conference - Winner", 15, "teams"),
            (8425, "NBA Eastern Conference - Atlantic Division", 5, "teams"), (2568, "NBA - In-Season Tournament Winner", 30, "teams"),
            (2569, "NBA - In-Season East Group A Winner", 5, "teams"), (2581, "NBA - Regular Season MVP", 31, "athletes")],
    "nhl": [(14495, "NHL - Hart Trophy Winner", 85, "athletes")],
    "mens-college-basketball": [(232692, "NCAA(B) - Winner", 103, "teams"), (201100, "NCAA(B) - To Make The Final 4", 102, "teams"),
                                (224653, "NCAA(B) - Big 12 Conference - Winner (reg. season)", 16, "teams")],
    "mlb": [],
    "nfl": [(1561, "NFL - Super Bowl Winner", 32, "teams"), (2737, "Pro Football (A) South Division - Winner", 4, "teams"),
            (2757, "Pro Football (A) Conference Winner", 16, "teams"), (1208, "Regular Season MVP", 68, "athletes")],
    "college-football": [(2758, "NCAA(F) - Championship", 44, "teams"), (2759, "NCAAF - FCS Championship Winner", 18, "teams"),
                         (4091, "NCAA(F) - Playoff - To reach the Championship Game", 42, "teams"), (15232, "NCAA(F) - Southeastern Conference", 12, "teams")],
}
FAIL = {"covers": False, "credits": 300}
PAID = []


class R:
    def __init__(self, body, headers=None):
        self.text = body if isinstance(body, str) else json.dumps(body)
        self.headers, self.status_code = headers or {}, 200

    def json(self):
        return json.loads(self.text)


def table(groups, labels, teams=32, season="2024"):
    odds = lambda t, c: f"+{400 + 100 * t + 10 * c}"
    n = len(labels)
    h = "<tr><td rowspan=2>Team</td>" + "".join(f"<td colspan={k}>{g}</td>" for g, k in groups) + "<td rowspan=2>Result</td></tr>"
    h += "<tr>" + "".join(f"<td>{l}</td>" for l in labels) + "</tr>"
    b = "".join(f"<tr><td>Team {t}</td>" + "".join(f"<td>{odds(t, c)}</td>" for c in range(n)) + f"<td>{'** WINNER **' if t == 0 else ''}</td></tr>" for t in range(teams))
    return f"<html><table><tr><td>menu</td></tr></table><table>{h}{b}</table></html>"


def fake(self, url, params=None, tries=3, timeout=30, headers=None):
    self.calls += 1
    p = params or {}
    if "covers.com" in url:
        if FAIL["covers"]:
            return 403, None
        m = re.search(r"/sportsoddshistory/([a-z-]+-odds)/$", url)
        if m:
            lg = m.group(1).replace("-odds", "")
            ys = [str(y) for y in range(2010, 2027)] if lg in ("nfl", "mlb", "college-football") else [f"{y}-{y+1}" for y in range(2010, 2027)]
            a = {"nfl": "sb", "nba": "finals"}.get(lg, "t")
            return 200, R("".join(f'<a href="/sportsoddshistory/{lg}-main/?y={y}&sa={lg}&a={a}">{y}</a><a href="/sportsoddshistory/{lg}-win/?y={y}&sa={lg}&t=win">w</a>' for y in ys))
        if "nfl-reg/" in url:
            return 200, R(table([("Regular season, prior to...", 18)], [f"Wk {i}" for i in range(1, 19)]))
        if "nfl-main/" in url:
            y = re.search(r"y=(\d+)", url).group(1)
            return 200, R(table([("Preseason, as of...", 6)], ["Feb 11", "Mar 1", "Apr 1", "May 1", "Jul 22", "Sep 5"]) + f'<a href="/sportsoddshistory/nfl-reg/?y={y}&sa=nfl&a=sb&p=">Regular Season</a>')
        if "-main/" in url:
            return 200, R(table([("Preseason, as of...", 3), ("Regular season, as of...", 4), ("Playoffs, prior to...", 2)], ["Jun 17", "Jul 3", "Oct 1", "Nov 1", "Dec 1", "Jan 1", "Mar 1", "Round 1", "Finals"], 30))
        return 200, R("<table><tr><td>Team</td><td>Win total</td></tr><tr><td>Bears</td><td>8.5</td></tr></table>")
    if "the-odds-api" in url:
        hd = {"x-requests-remaining": str(FAIL["credits"])}
        if url.endswith("/sports/"):
            return 200, R([{"key": c["odds"], "active": True} for c in common.LEAGUES.values()], hd)
        PAID.append(url); FAIL["credits"] -= 1
        o = [{"name": f"Team {i}", "price": 400 + 100 * i} for i in range(30)]
        return 200, R([{"bookmakers": [{"title": b, "markets": [{"key": "outrights", "outcomes": o}]} for b in ("DraftKings", "FanDuel")]}], hd)
    if url.endswith("/futures"):
        lg = re.search(r"leagues/([^/]+)/", url).group(1)
        items = [{"id": i, "name": n, "futures": [{"provider": {"name": "DraftKings"}, "books":
                 [{k[:-1]: {"$ref": f"http://x/{k}/{t+1}?lang=en"}, "value": f"+{300 + 90 * t}"} for t in range(c)]}]} for i, n, c, k in MARKETS[lg]]
        return 200, R({"count": len(items), "pageCount": 1, "items": items})
    if url.endswith("/teams"):
        return 200, R({"sports": [{"leagues": [{"teams": [{"team": {"id": str(i), "displayName": f"Team {i}"}} for i in range(1, 120)]}]}]})
    if url.endswith("/injuries"):
        if "college" in url:
            return 404, None
        return 200, R({"injuries": [{"id": "1", "displayName": "Team 1", "injuries": [
            {"status": "Out", "date": "2026-12-19T21:43Z", "athlete": {"displayName": "A B", "position": {"abbreviation": "G"}}, "details": {"type": "Achilles", "returnDate": "2027-01-10"}},
            {"status": "Out", "athlete": {"displayName": "C D"}}]}]})
    if url.endswith("/scoreboard"):
        if "-" in p.get("dates", ""):
            return 400, None                      # ESPN rejects date ranges
        return 200, R({"events": [{"id": str(i)} for i in range(8)]})
    if url.endswith("/odds"):
        return 200, R({"items": [{"spread": -3.5, "homeTeamOdds": {"moneyLine": -150}, "awayTeamOdds": {"moneyLine": 130}}]})
    return 206, R("x")


def main():
    # odds math and market names
    assert common.stake_to_win(100) == 50 and common.stake_to_win(500) == 10 and common.stake_to_win(5000) == 1 and common.stake_to_win(-200) == 100
    assert common.parse_american("8.5") is None and common.parse_american("+1,200") == 1200 and common.parse_american("EVEN") == 100
    want = {"NBA - Winner": "title", "NCAA(F) - Championship": "title", "MLB - National League - Winner": "conference", "Pro Football (N) West Division": "division",
            "NCAA(B) - To Make The Final 4": "reach a round", "NCAA(F) - Playoff - To reach the Semifinals": "reach a round", "NHL - Hart Trophy Winner": "award/player",
            "NBA - 6th Man of the Year": "award/player", "MLB  - World Series - Winner": "title", "NCAAF - FCS Championship Winner": "other",
            "NBA - In-Season West Group B Winner": "in-season cup", "NCAA(F) - Fred Biletnikoff Award": "award/player", "Total Regular Season Rushing TDs": "award/player", "Pro Football (A) - Winner": "conference"}
    for n, f in want.items():
        assert common.family(n) == f, (n, common.family(n))
    # rows with blanks and a gap column still line up
    p = common.parse_history("<table><tr><td>Team</td><td colspan=2>Preseason, as of</td><td></td><td colspan=2>Regular season, as of</td><td>Result</td></tr>"
                             "<tr><td></td><td>Jun 1</td><td>Aug 1</td><td></td><td>Nov 1</td><td>Dec 1</td><td></td></tr>"
                             + "".join(f"<tr><td>T{i}</td><td>+900</td><td>+800</td><td></td><td>{'' if i == 1 else '+700'}</td><td>-110</td><td></td></tr>" for i in range(6)) + "</table>")
    assert [c[3] for c in p["columns"]] == ["preseason"] * 2 + ["in-season"] * 2 and p["aligned"] and p["rows"][1][1] == {1: 900, 2: 800, 5: -110}, p

    common.Fetch.get = fake
    with tempfile.TemporaryDirectory() as tmp:
        archive.ARCHIVE = os.path.join(tmp, "archive"); data_check.ROOT = tmp
        data_check.main()
        rep = open(os.path.join(tmp, "reports", "data_check.md"), encoding="utf-8").read()
        nfl = next(l for l in rep.splitlines() if l.startswith("| NFL |"))
        assert "18 dates a season" in nfl, nfl
        assert len(PAID) == 6 and "| NBA | 2026: 6/6" in rep
        # same-day rerun without the odds pull keeps the paid rows
        rows, *_ = archive.run(odds=False)
        assert len(PAID) == 6 and any(r["source"] == "oddsapi" for r in rows)
        n1 = len(rows); rows, *_ = archive.run(odds=False); assert len(rows) == n1
        # low credits: nothing is spent
        FAIL["credits"] = 45; archive.run(odds=True); assert len(PAID) == 6
        # history site blocked: report still written
        FAIL.update(covers=True); data_check.main()
        assert "index page failed (HTTP 403)" in open(os.path.join(tmp, "reports", "data_check.md"), encoding="utf-8").read()
        if "--show" in sys.argv:
            print(rep)
    print("ALL OFFLINE TESTS PASSED")


if __name__ == "__main__":
    main()
