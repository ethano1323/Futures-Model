"""End-to-end test on fake futures prices with real teams and real past games.
python tests/test_backtest.py none   -> fair prices: nothing may be PROVEN
python tests/test_backtest.py over   -> prices that overreact to each move: the theory must be found"""
import os, re, sys, tempfile, zlib
from urllib.parse import parse_qs, urlparse

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
MODE = sys.argv[1] if len(sys.argv) > 1 else "none"
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
tmp = tempfile.mkdtemp()
os.environ.update(FE_DELAY="0", FE_CACHE=os.path.join(tmp, "cache"), FE_NOW="2026-12-22T15:00:00+00:00")
import backtest, common, history, names, ratings  # noqa: E402

CFB = "LSU,Clemson,Ohio State,Oklahoma,Georgia,Utah,Baylor,Alabama,Minnesota,Penn State,Oregon,Michigan,Wisconsin,Florida,Notre Dame,Auburn,Boise State,Iowa,Central Florida,San Diego State,Virginia Tech,Miami (FL),NC State,USC,Ole Miss,Texas A&M,Pittsburgh,BYU,TCU,Army".split(",")
CBB = "Virginia,Texas Tech,Michigan State,Auburn,Duke,Gonzaga,Kentucky,Purdue,North Carolina,Michigan,Houston,St Mary's (CA),St John's,St Louis,Central Florida,Connecticut,Miami (FL),Miami (OH),CS Fullerton,Texas San Antonio,UT-Arlington,Loyola Chicago,Illinois Chicago,Middle Tennessee State,Southern Mississippi,NC Central,Pennsylvania,Massachusetts,Charleston,Albany,St Bonaventure,St Joseph's,Hawaii,Seattle,William & Mary,Prairie View A&M".split(",")
PRO = {"NFL": sorted({f"City {v.title()}" for v in names.NFL.values()}), "NHL": sorted({f"City {v.title()}" for v in names.NHL.values()}),
       "NBA": "Atlanta Hawks,Boston Celtics,Brooklyn Nets,Charlotte Hornets,Chicago Bulls,Cleveland Cavaliers,Dallas Mavericks,Denver Nuggets,Detroit Pistons,Golden State Warriors,Houston Rockets,Indiana Pacers,LA Clippers,Los Angeles Lakers,Memphis Grizzlies,Miami Heat,Milwaukee Bucks,Minnesota Timberwolves,New Orleans Pelicans,New York Knicks,Oklahoma City Thunder,Orlando Magic,Philadelphia 76ers,Phoenix Suns,Portland Trail Blazers,Sacramento Kings,San Antonio Spurs,Toronto Raptors,Utah Jazz,Washington Wizards".split(","),
       "MLB": "Arizona Diamondbacks,Atlanta Braves,Baltimore Orioles,Boston Red Sox,Chicago Cubs,Chicago White Sox,Cincinnati Reds,Cleveland Indians,Colorado Rockies,Detroit Tigers,Houston Astros,Kansas City Royals,Los Angeles Angels,Los Angeles Dodgers,Miami Marlins,Milwaukee Brewers,Minnesota Twins,New York Mets,New York Yankees,Oakland Athletics,Philadelphia Phillies,Pittsburgh Pirates,San Diego Padres,San Francisco Giants,Seattle Mariners,St. Louis Cardinals,Tampa Bay Rays,Texas Rangers,Toronto Blue Jays,Washington Nationals".split(","),
       "CFB": CFB, "CBB": CBB}
COLS = {"NBA": (["Jun 22", "Oct 21"], ["Nov 1", "Dec 1", "Jan 1", "Feb 1", "All-Star Break", "Mar 1", "Apr 1"]),
        "NHL": (["Jun 17", "Oct 7"], ["Nov 1", "Dec 1", "Jan 1", "All-Star Break", "Mar 1", "Apr 1"]),
        "CBB": (["Apr 7", "Nov 3"], ["Dec 1", "Jan 1", "Feb 1", "Mar 1"]),
        "MLB": (["Nov 1", "Mar 25"], ["May 1", "Jun 1", "Jul 1", "All-Star Break", "Aug 1", "Sep 1"]),
        "NFL": ([], [f"Wk {i}" for i in range(1, 18)]),
        "CFB": (["Jan 20", "Aug 23"], [f"Wk {i}" for i in range(2, 13)] + ["Conf Champ"])}


def american(p):
    p = min(max(p, .0005), .98)
    a = 100 * (1 - p) / p if p < .5 else -100 * p / (1 - p)
    return f"{'+' if a > 0 else '-'}{max(100, int(round(abs(a) / 5) * 5))}"


def race(teams, labels, rng):
    """Teams accumulate points toward a finish; true win chance is simulated at each snapshot, so fair prices drift randomly."""
    n, T = len(teams), len(labels)
    x, step, noise = rng.normal(0, .9, n), .28, rng.normal(size=(6000, n))
    shown, prev = [], None
    for t in range(T):
        if t:
            x = x + rng.normal(0, step, n)
        z = x + noise * np.sqrt((T - t) * step ** 2 + .3)
        p = (np.bincount(z.argmax(1), minlength=n) + .5) / (6000 + .5 * n)
        q = p.copy()
        if MODE == "over" and prev is not None:
            q = p * np.exp(.6 * np.clip(np.log(p / prev), -1.5, 1.5)); q /= q.sum()
        prev = p
        i = q ** .93; shown.append(i / i.sum() * 1.18)
    return np.array(shown).T, int((x + rng.normal(size=n) * np.sqrt(step ** 2 + .3)).argmax())


def page(url):
    u = urlparse(url); q = {k: v[0] for k, v in parse_qs(u.query).items()}
    lg = q["sa"].upper(); rng = np.random.default_rng([zlib.crc32(url.encode()), SEED])
    pre, reg = COLS[lg]
    teams = list(PRO[lg]); rng.shuffle(teams)
    size = {"div": 5, "dv": 4, "reg": 12}.get(q["a"], 15 if q["a"] in ("east", "west", "afc", "nfc", "al", "nl") else len(teams))
    groups = [teams[i:i + size] for i in range(0, len(teams), size)][: (6 if size < 15 else 1)]
    html = "<html><div>menu</div>"
    for gi, tm in enumerate(g for g in groups if len(g) > 2):
        pr, win = race(tm, pre + reg, rng)
        html += f"<h3>Group {gi}</h3><table><tr><td>Team</td>" + (f"<td colspan={len(pre)}>Preseason, as of...</td>" if pre else "") + f"<td colspan={len(reg)}>Regular season, as of...</td><td>Result</td></tr>"
        html += "<tr><td></td>" + "".join(f"<td>{c}</td>" for c in pre + reg) + "<td></td></tr>"
        for k, t in enumerate(tm):
            html += f"<tr><td>{t}</td>" + "".join(f"<td>{american(v)}</td>" for v in pr[k]) + f"<td>{'** WINNER **' if k == win else ''}</td></tr>"
        html += "</table>"
    return html


class R:
    def __init__(self, t): self.text = t


calls = [0]
def fake(self, url, params=None, **k):
    calls[0] += 1
    return (500, None) if calls[0] == 5 else (200, R(page(url)))       # one failure: must be retried on the next run


def main():
    # college names from the real site must match real teams
    g = ratings.load_games()
    for lg, tm in PRO.items():
        have = set(g[g.league == lg].home_k)
        miss = [t for t in tm if names.key(lg, t) not in have]
        assert not miss, (lg, miss)
    d = history.dates("NBA", 2026, [(0, "", l, "") for l in ("Jun 22", "Oct 21", "Nov 1", "Jan 1", "All-Star Break", "Mar 1")], {})
    assert [str(x) for x in d] == ["2025-06-22", "2025-10-21", "2025-11-01", "2026-01-01", "2026-02-15", "2026-03-01"], d
    d = history.dates("MLB", 2026, [(0, "", l, "") for l in ("Nov 1", "Feb 10", "Jul 1", "All-Star Break", "Aug 1")], {})
    assert str(d[0]) == "2025-11-01" and str(d[-1]) == "2026-08-01", d
    common.Fetch.get = fake
    history.pull(); n = calls[0]
    history.pull(); assert calls[0] == n + 1, "resume should only pull the failed page"
    backtest.ROOT_REPORT = tmp
    backtest.ROOT = tmp
    import shutil; os.makedirs(os.path.join(tmp, "data", "hist")); shutil.copy(os.path.join(HERE, "..", "data", "hist", "games.csv.gz"), os.path.join(tmp, "data", "hist"))
    backtest.main()
    rep = open(os.path.join(tmp, "reports", "phase1_report.md"), encoding="utf-8").read()
    if "--show" in sys.argv:
        print(rep)
    import json
    v = json.load(open(os.path.join(tmp, "reports", "phase1_model.json")))["verdicts"]
    if MODE == "none":
        assert not any("PROVEN" in x for x in v.values()), v
    else:
        assert any("PROVEN" in v[r] for r in ("D1", "D2", "V1", "V2", "V3")), v
    print("PASSED", MODE, SEED, v)


if __name__ == "__main__":
    main()
