"""Phase 1 backtest: do futures prices overreact, and does a ratings-based model beat them? Writes reports/phase1_report.md."""
import json, os, sys

import numpy as np
import pandas as pd
from scipy.optimize import brentq, minimize

import history
from common import ROOT, family, read_gz, stake_to_win
from names import key
from ratings import League, load_games

FIT_END = 2018              # rules are judged on seasons up to here, then checked on later ones
FIRST_WF = 2013             # the model needs a few seasons to learn from before its first bet
MAX_PRICE = 5000
MOVE = 0.25                 # a "big" move: fair probability changes by about 22% down / 28% up between snapshots
STEADY = 0.10               # ratings count as steady if they fell by less than this many standard deviations
FEATS = ["logq", "s", "luck", "form", "move", "ds"]
NAMES = dict(logq="Market price", s="Team rating (game lines)", luck="Results better than lines", form="Hot/cold in last week or so",
             move="Futures price just rose", ds="Rating just rose")
RULES = {
    "A0": "Every team (baseline)", "D1": "Price dropped, rating steady (your theory)", "D2": "Any big price drop",
    "H1": "Any big price rise (control)", "V1": "Model EV 5%+", "V2": "Model EV 10%+", "V3": "Model EV 20%+",
}
TESTED = ["D1", "D2", "V1", "V2", "V3"]


def power(p):
    """Remove the book margin so longshots are shaved most. None if the board is incomplete or absurd."""
    t = p.sum()
    if not 1.0 <= t <= 2.6 or len(p) < 2:
        return None
    return p ** brentq(lambda k: (p ** k).sum() - 1, 0.5, 8) if t > 1.0005 else p


def build(df, games):
    """Attach fair probabilities, ratings and moves to every price."""
    df = df.copy()
    df["k"] = [key(l, t) for l, t in zip(df.league, df.team)]
    df["imp"] = np.where(df.price > 0, 100 / (df.price + 100), -df.price / (-df.price + 100))
    df = df.sort_values(["market", "snap"]).reset_index(drop=True)
    q = np.full(len(df), np.nan)
    for _, i in df.groupby(["market", "snap"]).indices.items():
        r = power(df.imp.values[i])
        if r is not None:
            q[i] = r
    df["q"] = q
    leagues = {lg: League(lg, games) for lg in df.league.unique()}
    for c in ("s", "r", "form"):
        df[c] = np.nan
    lined = {}
    vals = {c: df[c].values.copy() for c in ("s", "r", "form")}
    for (lg, s, d), i in df.groupby(["league", "season", "date"]).indices.items():
        L = leagues[lg]
        R = L.at(int(s), np.datetime64(d, "D") - np.timedelta64(1, "D"))   # one-day lag: a listed price may be from the night before
        lined.setdefault((lg, int(s)), []).append(R["has_m"])
        for j in i:
            t = L.ix.get(df.k.values[j])
            if t is not None:
                vals["s"][j], vals["r"][j], vals["form"][j] = R["m"][t], R["r"][t], R["f"][t]
    for c, v in vals.items():
        df[c] = v
    df["matched"] = df.s.notna()
    g = df.groupby(["market", "k"])
    df["logq"] = np.log(df.q)
    ok = g.snap.diff() == 1
    df["move"] = g.logq.diff().where(ok)
    df["ds"] = g.s.diff().where(ok)
    df["luck"] = df.r - df.s
    # next price change, as a return on a fair contract; `skip` avoids sharing a price with the earlier move
    nx, n2 = g.q.shift(-1), g.q.shift(-2)
    ok1, ok2 = g.snap.shift(-1) - df.snap == 1, g.snap.shift(-2) - df.snap == 2
    df["next"] = (nx / df.q - 1).where(ok1)
    df["skip"] = (n2 / nx - 1).where(ok1 & ok2)
    df["nq"] = nx.where(ok1)
    return df, lined


# ---------- model: conditional logit on who wins the market ----------
def matrix(df):
    d = df[df.q.notna()].copy()
    for c in ("s", "luck", "form", "move", "ds"):
        d[c] = d[c].fillna(d.groupby(["market", "snap"])[c].transform("mean")).fillna(0).clip(-4, 4)
    d["grp"] = d.groupby(["market", "snap"]).ngroup()
    k = d.groupby("grp").won.transform("sum")
    d["y"] = np.where(k > 0, d.won / k.replace(0, 1), 0.0)
    snaps = d.groupby("market").snap.transform("nunique")
    d["w"] = np.where(k > 0, 1.0 / snaps, 0.0)       # each market-season counts once, however many snapshots it has
    return d


def nll_grad(b, X, y, w, g, n):
    u = X @ b
    m = np.full(n, -np.inf); np.maximum.at(m, g, u)
    e = np.exp(u - m[g])
    den = np.bincount(g, e, n)
    p = e / den[g]
    lp = u - m[g] - np.log(den[g])
    pen = np.r_[2.0, np.full(len(b) - 1, 4.0)]
    c = b - np.r_[1.0, np.zeros(len(b) - 1)]
    return -(w * y * lp).sum() + 0.5 * (pen * c * c).sum(), -(X * (w * (y - p))[:, None]).sum(0) + pen * c


def fit(d, feats=FEATS):
    g = pd.factorize(d.grp)[0]
    X = d[feats].values
    a = (X, d.y.values, d.w.values, g, g.max() + 1)
    b0 = np.r_[1.0, np.zeros(len(feats) - 1)]
    r = minimize(nll_grad, b0, args=a, jac=True, method="BFGS")
    return r.x


def predict(d, b, feats=FEATS):
    g = pd.factorize(d.grp)[0]
    u = d[feats].values @ b
    m = np.full(g.max() + 1, -np.inf); np.maximum.at(m, g, u)
    e = np.exp(u - m[g])
    return e / np.bincount(g, e)[g]


def coef_z(d, b):
    """Cluster-robust z scores (cluster = league-season): is each input worth more than zero?"""
    p = predict(d, b)
    X = d[FEATS].values
    g = pd.factorize(d.grp)[0]
    xb = np.stack([np.bincount(g, p * X[:, j])[g] for j in range(X.shape[1])], 1)
    H = ((X - xb) * (d.w.values * p)[:, None]).T @ (X - xb) + np.diag(np.r_[2.0, np.full(X.shape[1] - 1, 4.0)])
    S = pd.DataFrame(X * (d.w.values * (d.y.values - p))[:, None]).groupby([d.league.values, d.season.values]).sum().values
    Hi = np.linalg.inv(H)
    se = np.sqrt(np.diag(Hi @ (S.T @ S) @ Hi))
    return (b - np.r_[1.0, np.zeros(len(b) - 1)]) / se


def walk_forward(d):
    d = d.copy(); d["p"] = np.nan; d["p0"] = np.nan
    for s in range(FIRST_WF, int(d.season.max()) + 1):
        tr, te = d[(d.season < s) & (d.w > 0)], d[d.season == s]
        if len(te) and tr.season.nunique() >= 4:
            d.loc[te.index, "p"] = predict(te, fit(tr))
            d.loc[te.index, "p0"] = predict(te, fit(tr, ["logq"]), ["logq"])     # the market alone, recalibrated the same way
    return d


# ---------- betting ----------
def bets(d):
    """First trigger only: at most one bet per team per market per season, $50 to win."""
    dec = np.where(d.price > 0, 1 + d.price / 100, 1 + 100 / -d.price)
    d = d.assign(ev=d.p * dec - 1, dec=dec)
    d = d[d.price <= MAX_PRICE]
    big = {
        "A0": d.snap == d.groupby("market").snap.transform("min"),
        "D1": (d.move <= -MOVE) & (d.ds >= -STEADY) & d.matched, "D2": d.move <= -MOVE, "H1": d.move >= MOVE,
        "V1": d.ev >= .05, "V2": d.ev >= .10, "V3": d.ev >= .20,
    }
    out = []
    for r, m in big.items():
        b = d[m.fillna(False)].sort_values("snap").drop_duplicates(["market", "k"])
        stake = np.array([stake_to_win(x) for x in b.price], dtype=float)
        k = d.groupby("market").apply(lambda x: x[x.won == 1].k.nunique(), include_groups=False).reindex(b.market).fillna(1).clip(lower=1).values
        out.append(b.assign(rule=r, stake=stake, profit=np.where(b.won == 1, stake * b.dec / k, 0) - stake))
    return pd.concat(out, ignore_index=True)


def perf(b):
    """bets, wins, staked, profit, ROI, z. A league-season is one cluster, since its bets share the same results."""
    if not len(b):
        return dict(n=0, w=0, stake=0.0, profit=0.0, roi=np.nan, z=np.nan)
    c = b.groupby(["league", "season"])[["stake", "profit"]].sum()
    roi = b.profit.sum() / b.stake.sum()
    e = c.profit - roi * c.stake
    se = np.sqrt((e ** 2).sum() * len(c) / max(1, len(c) - 1)) / b.stake.sum()
    return dict(n=len(b), w=int(b.won.sum()), stake=b.stake.sum(), profit=b.profit.sum(), roi=roi, z=roi / se if se > 0 and len(c) >= 5 else np.nan)


def verdict(f, v, a):
    if min(f["n"], v["n"]) < 40:
        return "too few bets"
    if f["roi"] > 0 and v["roi"] > 0:
        return "**PROVEN**" if a["z"] >= 2.5 else "**PROMISING**" if a["z"] >= 1.5 else "weak"
    return "fail"


def slope(x, y, w, cl):
    """Weighted slope with cluster-robust z."""
    k = np.isfinite(x) & np.isfinite(y) & np.isfinite(w)
    x, y, w, cl = x[k], y[k], w[k], cl[k]
    if len(x) < 100:
        return np.nan, np.nan, len(x)
    X = np.c_[np.ones(len(x)), x]
    A = np.linalg.inv((X * w[:, None]).T @ X)
    b = A @ (X * w[:, None]).T @ y
    S = pd.DataFrame(X * (w * (y - X @ b))[:, None]).groupby(cl).sum().values
    return b[1], b[1] / np.sqrt((A @ (S.T @ S) @ A)[1, 1]), len(x)


# ---------- report ----------
pc = lambda x: "" if not np.isfinite(x) else f"{x:+.1%}"
zz = lambda x: "" if not np.isfinite(x) else f"{x:+.1f}"


def report(df, d, b, note, lined, coefs, zs, unknown):
    L, w = [], None
    w = L.append
    P = {(r, s): perf(b[(b.rule == r) & x]) for r in RULES for s, x in (("fit", b.season <= FIT_END), ("val", b.season > FIT_END), ("all", b.season > 0))}
    res = {r: verdict(P[r, "fit"], P[r, "val"], P[r, "all"]) for r in TESTED}
    w("# Futures-Edge: Phase 1 backtest\n")
    w(f"{df.market.nunique():,} markets, {len(df):,} prices, seasons {df.season.min()}-{df.season.max()}. Stakes: to win $50, longest price +{MAX_PRICE}. "
      f"One bet per team per market per season, held to the end.\n")
    w("## 1. Verdict\n")
    w(f"Seasons to {FIT_END} are the first test; {FIT_END+1} on is the check. PROVEN = profitable in both with pooled z ≥ 2.5 (paper trading still required). PROMISING = both profitable, z ≥ 1.5.\n")
    w(f"| Rule | Bets | Wins | Staked | Profit | ROI to {FIT_END} | ROI since | ROI all | z | Verdict |\n|---|---|---|---|---|---|---|---|---|---|")
    for r, t in RULES.items():
        a = P[r, "all"]
        w(f"| {r}: {t} | {a['n']:,} | {a['w']} | ${a['stake']:,.0f} | ${a['profit']:+,.0f} | {pc(P[r,'fit']['roi'])} | {pc(P[r,'val']['roi'])} | {pc(a['roi'])} | {zz(a['z'])} | {res.get(r, '')} |")

    w("\n## 2. Do futures overreact?\n")
    w("After a price moves, does it keep going (+) or come back (-)? Fair prices would show 0. \"Skip\" leaves one snapshot between the two moves, so a single bad price can't create a false reversal. Trust Skip more.\n")
    w("| League | Prices | Next move per +10% move | z | Skip version | z |\n|---|---|---|---|---|---|")
    cl = (df.league + df.season.astype(str)).values
    for lg in ["All"] + sorted(df.league.unique()):
        m = np.ones(len(df), bool) if lg == "All" else (df.league == lg).values
        m = m & df.q.between(.005, .95).values
        s1, z1, n1 = slope(df.move.clip(-1.5, 1.5).values[m], df.next.values[m], df.q.values[m], cl[m])
        s2, z2, _ = slope(df.move.clip(-1.5, 1.5).values[m], df.skip.values[m], df.nq.values[m], cl[m])
        w(f"| {lg} | {n1:,} | {pc(s1*np.log(1.1))} | {zz(z1)} | {pc(s2*np.log(1.1))} | {zz(z2)} |")

    w("\n## 3. What the market misses\n")
    w("Who actually won, compared with the no-margin price. A positive weight means teams high on that input won more often than their price said. |z| of 2.5+ counts as a signal.\n")
    w("| Input | Weight | z | Reading |\n|---|---|---|---|")
    for f, c, z in zip(FEATS, coefs, zs):
        if f == "logq":
            rd = "calibration only: also reflects how the book margin is removed, so not a signal"
            w(f"| {NAMES[f]} (1 = fair) | {c:.2f} | {zz(z)} | {rd} |")
        else:
            rd = "no reliable signal" if abs(z) < 2.5 else "market underrates it" if c > 0 else "market overrates it"
            w(f"| {NAMES[f]} | {c:+.3f} | {zz(z)} | {rd} |")
    o = d[d.p.notna() & (d.w > 0)]
    e = (o.w * o.y * (np.log(o.p) - np.log(o.p0))).groupby([o.league, o.season]).sum()
    w(f"\nModel vs. the market price alone (recalibrated the same way), on seasons it had never seen: {e.sum():+.2f} log-likelihood over {o.market.nunique()} markets (z {zz(e.mean()/(e.std()/np.sqrt(len(e))))}). Above 0 means ratings and price moves add information.")

    w("\n## 4. By league\n")
    w("Read these as clues, not proof: with this many cells, a few look good by luck.\n")
    w("| League | " + " | ".join(f"{r} bets | {r} ROI (to {FIT_END} / since) | {r} z" for r in ("D1", "V2")) + " |\n|" + "---|" * 7)
    for col, vals in (("league", sorted(df.league.unique())), ("kind", ["title", "conference", "division"])):
        for v in vals:
            cells = []
            for r in ("D1", "V2"):
                x = b[(b.rule == r) & (b[col] == v)]
                a = perf(x)
                cells.append(f"{a['n']} | {pc(perf(x[x.season <= FIT_END])['roi'])} / {pc(perf(x[x.season > FIT_END])['roi'])} | {zz(a['z'])}")
            w(f"| {v} | " + " | ".join(cells) + " |")

    w("\n## 5. Where the book's margin bites (betting every team once, first price)\n")
    w("| Price | Bets | Wins | ROI |\n|---|---|---|---|")
    x = b[b.rule == "A0"]
    for lo, hi, t in ((-1e6, -1, "Odds-on"), (0, 300, "+100 to +300"), (301, 1000, "+301 to +1000"), (1001, 2500, "+1001 to +2500"), (2501, 5000, "+2501 to +5000")):
        y = x[x.price.between(lo, hi)]
        a = perf(y)
        w(f"| {t} | {a['n']:,} | {a['w']} | {pc(a['roi'])} |")

    w("\n## 6. Data health\n")
    w(f"- Tables read: {note['tables']}; skipped for unclear dates: {note['misaligned']}; no winner marked: {note['no_winner']}; undated columns: {note['undated']}")
    w(f"- Prices on incomplete boards (not used): {df.q.isna().mean():.1%}\n")
    w("| League | Markets | Snapshots per market | Median margin | Names matched | Seasons rated from game lines | Not matched (most common) |\n|---|---|---|---|---|---|---|")
    for lg, x in df.groupby("league"):
        h = x.groupby(["market", "snap"]).imp.sum()
        sn = x.groupby("market").snap.nunique().median()
        ls = [np.mean(v) > .5 for (l, _), v in lined.items() if l == lg]
        bad = ", ".join(x[~x.matched].team.value_counts().index[:8])
        w(f"| {lg} | {x.market.nunique()} | {sn:.0f} | {h.median()-1:.0%} | {x.matched.mean():.1%} | {sum(ls)} of {len(ls)} | {bad} |")
    if unknown:
        w("\nToday's ESPN market names, so Claude can confirm the labels: " + "; ".join(unknown))
    w("\nPrice history: [Sports Odds History by Covers](https://www.covers.com/sportsoddshistory/). Game results: nflverse, sportsdataverse, ESPN. Not financial advice.")
    return "\n".join(L) + "\n", res


def live_names():
    """Team-market names from the newest daily archive."""
    base = os.path.join(ROOT, "data", "archive")
    fs = sorted(os.path.join(p, f) for p, _, x in os.walk(base) for f in x if f.startswith("futures_"))
    if not fs:
        return []
    return sorted({f"{r['league']} {r['market']} = {family(r['market'])}" for r in read_gz(fs[-1])
                   if r["league"] in ("NFL", "MLB") and r["source"] == "espn" and family(r["market"]) != "award/player"})


def main():
    c = history.load()
    if not c:
        sys.exit("STOPPED: no price history saved yet. Run history.py first.")
    games = load_games()
    df, note = history.table(c, games)
    if not len(df):
        sys.exit("STOPPED: the history pages held no usable prices. Send Claude this log.")
    df, lined = build(df, games)
    d = walk_forward(matrix(df))
    full = d[d.w > 0]
    coefs = fit(full)
    text, res = report(df, d, bets(d), note, lined, coefs, coef_z(full, coefs), live_names())
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    with open(os.path.join(ROOT, "reports", "phase1_report.md"), "w", encoding="utf-8") as f:
        f.write(text)
    with open(os.path.join(ROOT, "reports", "phase1_model.json"), "w") as f:
        json.dump(dict(features=FEATS, weights=[round(float(x), 4) for x in coefs], verdicts=res), f, indent=1)
    print("Wrote reports/phase1_report.md"); print(res)
    return df, d


if __name__ == "__main__":
    main()
