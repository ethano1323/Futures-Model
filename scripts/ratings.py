"""Team ratings from earlier games only: a results rating, a market rating (from point spreads / moneylines), and recent form."""
import os

import numpy as np
import pandas as pd

from common import ROOT
from names import key

# cap = biggest margin that counts; hl = half-life in days; lam = pull toward last season (in games); rho = share of last season kept
P = {
    "NFL": dict(cap=24, hl=100, lam=5.0, rho=0.6, mhl=20, mlam=0.75, mrho=0.6, recent=8),
    "CFB": dict(cap=35, hl=150, lam=2.0, rho=0.9, mhl=60, mlam=1.0, mrho=0.8, recent=8),
    "NBA": dict(cap=25, hl=60, lam=8.0, rho=0.7, mhl=10, mlam=1.0, mrho=0.7, recent=10),
    "CBB": dict(cap=25, hl=150, lam=2.0, rho=0.85, mhl=30, mlam=2.0, mrho=0.7, recent=10),
    "NHL": dict(cap=3, hl=120, lam=45.0, rho=0.6, mhl=14, mlam=1.5, mrho=0.7, recent=10),
    "MLB": dict(cap=6, hl=180, lam=60.0, rho=0.6, mhl=30, mlam=2.0, mrho=0.75, recent=10),
}


def read_games():
    """Past games: games_1.csv ... games_4.csv in the main folder (or data/hist), else the single compressed file."""
    for d in (ROOT, os.path.join(ROOT, "data", "hist")):
        parts = [os.path.join(d, f"games_{i}.csv") for i in range(1, 5)]
        have = [p for p in parts if os.path.exists(p)]
        if len(have) == 4:
            return pd.concat([pd.read_csv(p, low_memory=False) for p in parts], ignore_index=True)
        if have:
            raise SystemExit("STOPPED: missing " + ", ".join(os.path.basename(p) for p in parts if p not in have) + ". Upload it next to the other games files.")
    for d in (os.path.join(ROOT, "data", "hist"), ROOT):
        for n in ("games.csv.gz", "games.csv"):
            if os.path.exists(os.path.join(d, n)):
                return pd.read_csv(os.path.join(d, n), low_memory=False)
    raise SystemExit("STOPPED: past games not found. Upload games_1.csv to games_4.csv to the main folder of the repo.")


def load_games():
    g = read_games()
    g["date"] = pd.to_datetime(g.date)
    for lg, i in g.groupby("league").groups.items():
        for c in ("home", "away"):
            m = {n: key(lg, n) for n in g.loc[i, c].unique()}
            g.loc[i, c + "_k"] = g.loc[i, c].map(m)
    return g


def solve(h, a, y, w, neutral, n, lam, prior):
    """Weighted ridge: y = r[h] - r[a] + hfa. Shrinks toward `prior`. Returns (ratings, hfa)."""
    home = (1 - neutral).astype(float)
    A = np.zeros((n + 1, n + 1)); b = np.zeros(n + 1)
    yy = y - (prior[h] - prior[a])
    np.add.at(A, (h, h), w); np.add.at(A, (a, a), w)
    np.add.at(A, (h, a), -w); np.add.at(A, (a, h), -w)
    np.add.at(A, (h, n), w * home); np.add.at(A, (n, h), w * home)
    np.add.at(A, (a, n), -w * home); np.add.at(A, (n, a), -w * home)
    A[n, n] = (w * home).sum() + 1.0
    np.add.at(b, h, w * yy); np.add.at(b, a, -w * yy); b[n] = (w * home * yy).sum()
    A[np.arange(n), np.arange(n)] += lam
    x = np.linalg.solve(A, b)
    return x[:n] + prior, x[n]


class League:
    def __init__(self, lg, games):
        self.lg, self.p = lg, P[lg]
        self.g = games[games.league == lg].sort_values("date").reset_index(drop=True)
        self.teams = sorted(set(self.g.home_k) | set(self.g.away_k))
        self.ix = {t: i for i, t in enumerate(self.teams)}
        self.final = {}
        self.cache = {}

    def _season(self, s):
        if s not in self.cache:
            d = self.g[self.g.season == s]
            self.cache[s] = dict(d=d.date.values.astype("datetime64[D]"), h=d.home_k.map(self.ix).values, a=d.away_k.map(self.ix).values,
                                 y=np.clip((d.hs - d["as"]).values.astype(float), -self.p["cap"], self.p["cap"]), l=d.line.values.astype(float), n=d.neutral.values)
        return self.cache[s]

    def _prior(self, s):
        """Last season's final ratings, shrunk. Falls back to zero for the first season on file."""
        if s - 1 not in self.final:
            if not len(self._season(s - 1)["d"]):
                z = np.zeros(len(self.teams))
                return z, z, False
            r = self.at(s - 1, np.datetime64("2100-01-01"), raw=True)
            self.final[s - 1] = (r["r"], r["m"], r["has_m"])
        r, m, ok = self.final[s - 1]
        return r * self.p["rho"], m * self.p["mrho"], ok

    def at(self, s, day, raw=False):
        """Ratings using only games before `day`."""
        c, p, n = self._season(s), self.p, len(self.teams)
        pr, pm, ok = self._prior(s)
        k = c["d"] < day
        last = c["d"][k].max() if k.any() else day
        ref = min(day, last + np.timedelta64(1, "D"))
        age = (ref - c["d"][k]).astype(float)
        h, a, y, l, nt = c["h"][k], c["a"][k], c["y"][k], c["l"][k], c["n"][k]
        r, hfa = solve(h, a, y, 0.5 ** (age / p["hl"]), nt, n, p["lam"], pr) if k.any() else (pr, 0.0)
        q = np.isfinite(l)
        has = q.sum() >= 0.5 * max(1, k.sum()) and q.sum() > 0
        if has:
            m, mh = solve(h[q], a[q], l[q], 0.5 ** (age[q] / p["mhl"]), nt[q], n, p["mlam"],
                          r if self.lg in ("CFB", "CBB") else pm if ok else np.zeros(n))    # many college games have no line
        elif ok and not k.any():
            m, mh, has = pm, 0.0, True                                     # preseason: carried over from last season's lines
        else:
            m, mh = r, hfa
        if raw:
            return dict(r=r, m=m, has_m=has)
        # Form: how far recent results beat the line (or the rating, where no line exists), averaged over the last few days
        rec = age <= p["recent"]
        exp = np.where(np.isfinite(l) & (self.lg not in ("NHL", "MLB")), l, r[h] - r[a] + hfa * (1 - nt))
        res = (y - exp)[rec]
        f, cnt = np.zeros(n), np.zeros(n)
        np.add.at(f, h[rec], res); np.add.at(f, a[rec], -res)
        np.add.at(cnt, h[rec], 1); np.add.at(cnt, a[rec], 1)
        f = f / np.sqrt(np.maximum(cnt, 1)) / p["cap"]
        z = lambda v: (v - v.mean()) / (v.std() + 1e-9)
        return dict(r=z(r), m=z(m), f=f, has_m=bool(has), games=int(k.sum()))
