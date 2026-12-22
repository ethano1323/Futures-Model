"""Daily snapshot of every free futures price plus injuries. Starts the in-season history the model needs."""
import json, os, sys

from common import ARCHIVE, FIELDS, LEAGUES, Fetch, current_season, espn_futures, espn_injuries, espn_teams, odds_api_titles, read_gz, today_ct, write_gz

INJ = ["date", "league", "team_id", "team", "player", "pos", "status", "injury", "return_date", "updated"]


def run(odds=None):
    fx, d = Fetch(), today_ct()
    day = d.isoformat()
    rows, inj, status = [], [], {}
    for lg in LEAGUES:
        season = current_season(lg)
        st, got = espn_futures(fx, lg, season)
        names = espn_teams(fx, lg) if got else {}
        for r in got:
            side = names.get(r["side_id"]) if r["side_type"] == "team" else None
            rows.append(dict(r, date=day, league=lg, source="espn", side=side or f"{r['side_type']} {r['side_id']}"))
        ist, li = espn_injuries(fx, lg)
        inj += [dict(x, date=day) for x in li]
        status[lg] = dict(season=season, http=st, prices=len(got), injuries_http=ist, injuries=len(li))
        print(f"{lg}: {len(got)} futures prices, {len(li)} injuries")

    key = (os.environ.get("ODDS_API_KEY") or "").strip()
    path = os.path.join(ARCHIVE, f"{d.year}", f"futures_{day}.csv.gz")
    want = odds if odds is not None else d.weekday() == 1  # Tuesdays, after Monday's games settle in
    notes = []
    if want and key:
        t, notes = odds_api_titles(fx, key)
        rows += [dict(x, date=day) for x in t]
    elif want:
        notes = ["No ODDS_API_KEY secret found, so title odds from other books were skipped."]
    else:
        notes = ["Multi-book title odds are pulled on Tuesdays only."]
    print("\n".join(notes))

    # A second run the same day must not lose what the first one already paid for or found.
    if os.path.exists(path):
        have = {(r["league"], r["source"]) for r in rows}
        rows += [r for r in read_gz(path) if (r["league"], r["source"]) not in have]
    if not rows:
        sys.exit("STOPPED: no futures prices came back from any source. Run it again in an hour.")
    rows.sort(key=lambda r: (r["league"], r["source"], r["market_id"], r["book"], int(r["price"]) if int(r["price"]) > 0 else -1e6 - int(r["price"]), r["side"]))
    write_gz(path, rows, FIELDS)
    if inj:
        write_gz(os.path.join(ARCHIVE, f"{d.year}", f"injuries_{day}.csv.gz"), inj, INJ)
    with open(os.path.join(ARCHIVE, "status.json"), "w") as f:
        json.dump(dict(date=day, leagues=status, odds_api=notes, prices=len(rows)), f, indent=1)
    print(f"Saved {len(rows)} prices and {len(inj)} injuries for {day}")
    return rows, inj, status, notes


if __name__ == "__main__":
    run(True if "--odds" in sys.argv else None)
