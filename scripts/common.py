"""Shared settings, web access, odds math and parsers for Futures-Edge."""
import csv, gzip, io, os, re, time
from datetime import datetime, timedelta, timezone

import requests
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVE = os.path.join(ROOT, "data", "archive")

LEAGUES = {
    "NBA": dict(espn="basketball/nba", odds="basketball_nba_championship_winner", covers="nba-odds", live="basketball/nba"),
    "NHL": dict(espn="hockey/nhl", odds="icehockey_nhl_championship_winner", covers="nhl-odds", live="hockey/nhl"),
    "CBB": dict(espn="basketball/mens-college-basketball", odds="basketball_ncaab_championship_winner", covers="college-basketball-odds", live="basketball/ncaab"),
    "MLB": dict(espn="baseball/mlb", odds="baseball_mlb_world_series_winner", covers="mlb-odds", live="baseball/mlb"),
    "NFL": dict(espn="football/nfl", odds="americanfootball_nfl_super_bowl_winner", covers="nfl-odds", live="football/nfl"),
    "CFB": dict(espn="football/college-football", odds="americanfootball_ncaaf_championship_winner", covers="college-football-odds", live="football/ncaaf"),
}
UA = {"User-Agent": "Mozilla/5.0 (compatible; Futures-Edge personal research)"}
FIELDS = ["date", "league", "source", "book", "market_id", "market", "family", "side_type", "side_id", "side", "price"]


def now():
    v = os.environ.get("FE_NOW")
    return datetime.fromisoformat(v) if v else datetime.now(timezone.utc)


def today_ct():
    """Calendar date in US Central time (CST offset is close enough for a morning job)."""
    return (now() - timedelta(hours=6)).date()


def current_season(lg, d=None):
    """ESPN season number. NBA/NHL/CBB use the ending year; MLB rolls over in November."""
    d = d or today_ct()
    if lg in ("NFL", "CFB"):
        return d.year if d.month >= 3 else d.year - 1
    if lg == "MLB":
        return d.year + 1 if d.month >= 11 else d.year
    return d.year + 1 if d.month >= 7 else d.year


# ---------- web ----------
class Fetch:
    """GET with retries. Never raises: returns (status, response or None)."""
    def __init__(self, delay=0.0):
        self.s = requests.Session()
        self.s.headers.update(UA)
        self.delay = delay
        self.calls = 0

    def get(self, url, params=None, tries=3, timeout=30, headers=None):
        status = 0
        for i in range(tries):
            if self.delay:
                time.sleep(self.delay)
            self.calls += 1
            try:
                r = self.s.get(url, params=params, timeout=timeout, headers=headers)
                status = r.status_code
                if status in (200, 206):
                    return status, r
                if status in (400, 401, 403, 404, 422):
                    return status, None
            except requests.RequestException:
                status = 0
            if i < tries - 1:
                time.sleep(1.5 * (i + 1))
        return status, None

    def json(self, url, params=None, **k):
        status, r = self.get(url, params, **k)
        if r is None:
            return status, None
        try:
            return status, r.json()
        except ValueError:
            return status, None


# ---------- odds math ----------
def parse_american(x):
    """'+450' -> 450. Returns None for anything that isn't a valid American price."""
    if x is None:
        return None
    t = str(x).strip().replace("\u2212", "-").replace("\u2013", "-").replace(",", "")
    if t.upper() in ("EVEN", "EV", "PK"):
        return 100
    if not re.fullmatch(r"[+-]?\d+(\.0+)?", t):
        return None
    v = int(float(t))
    return v if abs(v) >= 100 else None


def implied(a):
    return 100 / (a + 100) if a > 0 else -a / (-a + 100)


def stake_to_win(a, target=50.0):
    """Ethan's rule: every future is sized to profit $50."""
    return target * 100 / a if a > 0 else target * -a / 100


# ---------- market names ----------
def family(name):
    n = name.lower()
    if re.search(r"mvp|player of|rookie|coach|award|trophy|heisman|cy young|biletnikoff|total regular season|6th man|most improved|leader", n):
        return "award/player"
    if "fcs" in n:
        return "other"
    if re.search(r"group [a-z] winner|in-season tournament", n):
        return "in-season cup"
    if re.search(r"miss.*playoff|make.*playoff", n):
        return "make/miss playoffs"
    if re.search(r"final 4|final four|semifinal|reach|championship game", n):
        return "reach a round"
    if re.search(r"win total|wins|over/under|season points", n):
        return "win total"
    if "division" in n:
        return "division"
    if re.search(r"\(a\)|\(n\)|\bafc\b|\bnfc\b", n) and "super bowl" not in n:
        return "conference"
    if re.search(r"conference|national league|american league|conf\b", n):
        return "conference"
    if re.search(r"super bowl|world series|stanley cup|championship|- winner|champion|title", n):
        return "title"
    return "other"


SLOTS = {"title": 1, "conference": 1, "division": 1, "award/player": 1, "in-season cup": 1}


def hold(prices, slots=1):
    """Sum of implied probabilities above what a fair book would show."""
    return sum(implied(p) for p in prices) / slots - 1


# ---------- ESPN ----------
CORE = "https://sports.core.api.espn.com/v2/sports"
SITE = "https://site.api.espn.com/apis/site/v2/sports"


def core_path(lg):
    sport, league = LEAGUES[lg]["espn"].split("/")
    return f"{CORE}/{sport}/leagues/{league}"


def ref_id(ref):
    m = re.search(r"/(teams|athletes)/(\d+)", ref or "")
    return (("team" if m.group(1) == "teams" else "athlete"), m.group(2)) if m else (None, None)


def parse_espn_futures(js):
    """ESPN futures JSON -> list of dicts (market_id, market, family, book, side_type, side_id, price)."""
    out = []
    for it in (js or {}).get("items", []) or []:
        name = " ".join((it.get("displayName") or it.get("name") or "").split())
        for f in it.get("futures", []) or []:
            book = (f.get("provider") or {}).get("name") or "?"
            for b in f.get("books", []) or []:
                ref = (b.get("team") or b.get("athlete") or {}).get("$ref")
                kind, sid = ref_id(ref)
                price = parse_american(b.get("value"))
                if sid and price is not None:
                    out.append(dict(market_id=str(it.get("id")), market=name, family=family(name),
                                    book=book, side_type=kind, side_id=sid, price=price))
    return out


def espn_futures(fx, lg, season):
    rows, page, pages, status = [], 1, 1, 0
    while page <= pages and page <= 10:
        status, js = fx.json(f"{core_path(lg)}/seasons/{season}/futures", {"limit": 100, "page": page})
        if not js:
            break
        rows += parse_espn_futures(js)
        pages = int(js.get("pageCount") or 1)
        page += 1
    return status, rows


def espn_teams(fx, lg):
    _, js = fx.json(f"{SITE}/{LEAGUES[lg]['espn']}/teams", {"limit": 1000})
    out = {}
    for s in (js or {}).get("sports", []) or []:
        for l in s.get("leagues", []) or []:
            for t in l.get("teams", []) or []:
                t = t.get("team", {})
                out[str(t.get("id"))] = t.get("displayName")
    return out


def espn_injuries(fx, lg):
    status, js = fx.json(f"{SITE}/{LEAGUES[lg]['espn']}/injuries")
    out = []
    for t in (js or {}).get("injuries", []) or []:
        for i in t.get("injuries", []) or []:
            a, d = i.get("athlete") or {}, i.get("details") or {}
            out.append(dict(league=lg, team_id=str(t.get("id")), team=t.get("displayName"), player=a.get("displayName"),
                            pos=(a.get("position") or {}).get("abbreviation"), status=i.get("status"),
                            injury=d.get("type"), return_date=d.get("returnDate"), updated=i.get("date")))
    return status, out


# ---------- The Odds API (title winners, many books) ----------
def odds_api_titles(fx, key, reserve=60):
    """Returns (rows, notes). The sport list is free; each title pull costs 1 credit."""
    base = "https://api.the-odds-api.com/v4/sports"
    notes, rows = [], []
    status, r = fx.get(base + "/", {"apiKey": key, "all": "true"})
    if r is None:
        return rows, [f"The Odds API did not answer (HTTP {status}). Check the ODDS_API_KEY secret."]
    left = float(r.headers.get("x-requests-remaining") or 0)
    active = {s["key"]: s.get("active") for s in r.json()}
    for lg, c in LEAGUES.items():
        k = c["odds"]
        if k not in active:
            notes.append(f"{lg}: title market not listed ({k})")
            continue
        if not active[k]:
            notes.append(f"{lg}: title market listed but not open right now")
            continue
        if left <= reserve:
            notes.append(f"{lg}: skipped to protect your other models ({left:.0f} credits left)")
            continue
        status, r2 = fx.get(f"{base}/{k}/odds/", {"apiKey": key, "regions": "us", "markets": "outrights", "oddsFormat": "american"})
        if r2 is None:
            notes.append(f"{lg}: pull failed (HTTP {status})")
            continue
        left = float(r2.headers.get("x-requests-remaining") or left - 1)
        books = set()
        for ev in r2.json():
            for b in ev.get("bookmakers", []):
                for m in b.get("markets", []):
                    if m.get("key") != "outrights":
                        continue
                    for o in m.get("outcomes", []):
                        p = parse_american(o.get("price"))
                        if p is not None:
                            books.add(b["title"])
                            rows.append(dict(league=lg, source="oddsapi", book=b["title"], market_id=k, market=f"{lg} title",
                                             family="title", side_type="team", side_id="", side=o["name"], price=p))
        notes.append(f"{lg}: {len(books)} books ({', '.join(sorted(books)) or 'none'})")
    notes.append(f"Credits left this month: {left:.0f}")
    return rows, notes


# ---------- Sports Odds History (Covers) tables ----------
def _grid(rows):
    """Expand colspan/rowspan so every cell sits in its true column."""
    grid, carry = [], {}
    for tr in rows:
        line, col = [], 0
        cells = tr.find_all(["td", "th"], recursive=False)
        i = 0
        while i < len(cells) or col in carry:
            if col in carry:
                txt, n = carry[col]
                line.append(txt)
                if n > 1:
                    carry[col] = (txt, n - 1)
                else:
                    del carry[col]
                col += 1
                continue
            c = cells[i]; i += 1
            txt = " ".join(c.get_text(" ").split())
            cs, rs = _int(c.get("colspan")), _int(c.get("rowspan"))
            for _ in range(cs):
                line.append(txt)
                if rs > 1:
                    carry[col] = (txt, rs - 1)
                col += 1
        grid.append(line)
    return grid


def _int(v):
    try:
        return max(1, min(60, int(v)))
    except (TypeError, ValueError):
        return 1


def parse_tables(html):
    """Every odds table on the page, in order, each with the heading that sits above it."""
    out = []
    for tb in BeautifulSoup(html, "html.parser").find_all("table"):
        if tb.find("table"):
            continue
        r = parse_history(str(tb), least=2)
        if r:
            h = tb.find_previous(["h1", "h2", "h3", "h4", "h5", "strong", "b"])
            r["title"] = " ".join(h.get_text(" ").split())[:60] if h else ""
            out.append(r)
    return out


def parse_history(html, least=4):
    """Largest odds table on the page -> dict(columns, rows, header, sample, winner, aligned) or None.
    columns: [(index, group, label, phase)], rows: [(team, {index: price})]"""
    best = None
    for tb in BeautifulSoup(html, "html.parser").find_all("table"):
        trs = [t for t in tb.find_all("tr") if t.find_parent("table") is tb]
        g = _grid(trs)
        data = [i for i, l in enumerate(g) if l and l[0] and sum(parse_american(x) is not None for x in l[1:]) >= 1]
        if len(data) < least or (best and len(data) <= len(best[1])):
            continue
        best = (g, data)
    if not best:
        return None
    g, data = best
    head = [l for l in g[:data[0]] if l]
    width = max(len(g[i]) for i in data)
    cols = []
    for c in range(1, width):
        n = sum(parse_american(g[i][c]) is not None for i in data if c < len(g[i]))
        if not n:
            continue
        group = head[0][c] if head and c < len(head[0]) else ""
        label = head[-1][c] if head and c < len(head[-1]) else ""
        cols.append((c, group, label, phase(group, label)))
    won = [any(re.search(r"winner|\bwon\b", x, re.I) for x in g[i][1:]) for i in data]
    winner = any(re.search(r"winner|won|champion", x, re.I) for i in data for x in g[i][1:])
    rows = [(g[i][0], {c: parse_american(g[i][c]) for c, *_ in cols if c < len(g[i]) and parse_american(g[i][c]) is not None}) for i in data]
    return dict(columns=cols, rows=rows, header=head, sample=g[data[0]], winner=winner, won=won,
                aligned=bool(head) and len(head[-1]) == len(g[data[0]]) and all(l for _, _, l, _ in cols))


def phase(group, label):
    g = group.lower()
    if "playoff" in g or "post" in g or "tournament" in g:
        return "playoffs"
    if "regular" in g or re.match(r"(wk|week)\b", label.lower()):
        return "in-season"
    if "preseason" in g:
        return "preseason"
    return "unknown"


# ---------- archive ----------
def write_gz(path, rows, fields):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fields, extrasaction="ignore", lineterminator="\n")
    w.writeheader(); w.writerows(rows)
    with open(path, "wb") as f:
        f.write(gzip.compress(buf.getvalue().encode(), mtime=0))


def read_gz(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return list(csv.DictReader(f))
