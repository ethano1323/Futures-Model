"""One key per team, so Sports Odds History names line up with game results."""
import re, unicodedata

NFL = dict(ARI="cardinals", ATL="falcons", BAL="ravens", BUF="bills", CAR="panthers", CHI="bears", CIN="bengals", CLE="browns", DAL="cowboys", DEN="broncos",
           DET="lions", GB="packers", HOU="texans", IND="colts", JAX="jaguars", KC="chiefs", LA="rams", STL="rams", LAC="chargers", SD="chargers", LV="raiders",
           OAK="raiders", MIA="dolphins", MIN="vikings", NE="patriots", NO="saints", NYG="giants", NYJ="jets", PHI="eagles", PIT="steelers", SEA="seahawks",
           SF="49ers", TB="buccaneers", TEN="titans", WAS="commanders")
NHL = dict(ANA="ducks", ARI="utah", PHX="utah", UTA="utah", ATL="jets", WPG="jets", BOS="bruins", BUF="sabres", CAR="hurricanes", CBJ="blue jackets", CGY="flames",
           CHI="blackhawks", COL="avalanche", DAL="stars", DET="red wings", EDM="oilers", FLA="panthers", LAK="kings", MIN="wild", MTL="canadiens", NJD="devils",
           NSH="predators", NYI="islanders", NYR="rangers", OTT="senators", PHI="flyers", PIT="penguins", SEA="kraken", SJS="sharks", STL="blues", TBL="lightning",
           TOR="maple leafs", VAN="canucks", VGK="golden knights", WSH="capitals")
RENAMED = {"redskins": "commanders", "football team": "commanders", "washington": "commanders", "bobcats": "hornets", "supersonics": "thunder", "sonics": "thunder",
           "thrashers": "jets", "coyotes": "utah", "mammoth": "utah", "hockey club": "utah", "indians": "guardians", "devil rays": "rays", "blazers": "trail blazers",
           "leafs": "maple leafs", "knights": "golden knights", "wings": "red wings", "jackets": "blue jackets", "a's": "athletics", "sixers": "76ers"}
TWO = ("red sox", "white sox", "blue jays", "maple leafs", "golden knights", "red wings", "blue jackets", "trail blazers", "football team", "hockey club", "devil rays")
COLLEGE = {
    "central florida": "ucf", "connecticut": "uconn", "southern mississippi": "southern miss", "texas san antonio": "utsa", "texas arlington": "ut arlington",
    "texas el paso": "utep", "cs fullerton": "cal state fullerton", "cs northridge": "cal state northridge", "cs bakersfield": "cal state bakersfield",
    "miami fl": "miami", "miami florida": "miami", "miami ohio": "miami oh", "umass": "massachusetts", "middle tennessee state": "middle tennessee", "mtsu": "middle tennessee",
    "illinois chicago": "uic", "ualbany": "albany", "louisiana state": "lsu", "seattle u": "seattle", "app state": "appalachian state", "mississippi": "ole miss",
    "north carolina state": "nc state", "southern california": "usc", "brigham young": "byu", "texas christian": "tcu", "southern methodist": "smu",
    "louisiana lafayette": "louisiana", "ul lafayette": "louisiana", "louisiana monroe": "ul monroe", "nc central": "north carolina central", "nc asheville": "unc asheville",
    "nc greensboro": "unc greensboro", "nc wilmington": "unc wilmington", "penn": "pennsylvania", "college of charleston": "charleston", "arkansas little rock": "little rock",
    "ualr": "little rock", "wisconsin milwaukee": "milwaukee", "wisconsin green bay": "green bay", "nebraska omaha": "omaha", "missouri kansas city": "kansas city",
    "umkc": "kansas city", "detroit": "detroit mercy", "liu brooklyn": "long island university", "liu": "long island university", "long island": "long island university",
    "florida intl": "florida international", "fiu": "florida international", "fau": "florida atlantic", "sam houston state": "sam houston", "mcneese state": "mcneese",
    "nicholls state": "nicholls", "grambling state": "grambling", "southeastern louisiana": "se louisiana", "st francis ny": "saint francis brooklyn",
    "tennessee martin": "ut martin", "unc": "north carolina", "army west point": "army", "pitt": "pittsburgh", "saint johns ny": "saint johns", "saint marys ca": "saint marys",
    "loyola illinois": "loyola chicago", "loyola il": "loyola chicago", "cal": "california", "nevada las vegas": "unlv", "virginia commonwealth": "vcu", "wm mary": "william mary",
    "houston baptist": "houston christian", "dixie state": "utah tech", "ipfw": "purdue fort wayne", "texas am corpus christi": "texas am corpus christi",
    "saint thomas mn": "saint thomas minnesota", "queens": "queens university", "american": "american university", "citadel": "the citadel", "usf": "south florida",
    "central connecticut state": "central connecticut", "etsu": "east tennessee state", "uconn huskies": "uconn", "san jose st": "san jose state",
}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"['`.&()]", " " if False else "", s.replace("&", "").replace("(", " ").replace(")", " "))
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    s = re.sub(r"^st ", "saint ", s)
    return re.sub(r" st$", " state", s)


def key(lg, name):
    name = re.sub(r"\*+.*$|\[.*?\]", "", str(name)).strip()
    if lg == "NFL" and name in NFL:
        return NFL[name]
    if lg == "NHL" and name in NHL:
        return NHL[name]
    if lg in ("CFB", "CBB"):
        n = norm(name)
        return COLLEGE.get(n, n)
    n = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().strip()
    if lg == "NBA" and "new orleans" in n:
        return "pelicans"
    if lg == "NHL" and n.startswith(("utah", "arizona", "phoenix")):
        return "utah"
    n = next((t for t in TWO if n.endswith(t)), n if n in RENAMED else n.split()[-1] if n else "")
    return RENAMED.get(n, n)
