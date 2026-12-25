"""Public figures of the apps, read from Google Play and the App Store."""
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

COUNTRIES = {
    "us": "the US", "es": "Spain", "mx": "Mexico", "co": "Colombia", "ar": "Argentina", "cl": "Chile", "pe": "Peru",
    "br": "Brazil", "ec": "Ecuador", "bo": "Bolivia", "uy": "Uruguay", "py": "Paraguay", "ve": "Venezuela",
    "cr": "Costa Rica", "pa": "Panama", "gt": "Guatemala", "sv": "El Salvador", "hn": "Honduras", "ni": "Nicaragua",
    "do": "Dominican Rep.", "pt": "Portugal", "fr": "France", "it": "Italy", "de": "Germany", "gb": "the UK",
    "ie": "Ireland", "nl": "Netherlands", "be": "Belgium", "ch": "Switzerland", "at": "Austria", "pl": "Poland",
    "ro": "Romania", "se": "Sweden", "no": "Norway", "dk": "Denmark", "fi": "Finland", "gr": "Greece", "cz": "Czechia",
    "hu": "Hungary", "tr": "Turkey", "il": "Israel", "ae": "the UAE", "sa": "Saudi Arabia", "eg": "Egypt",
    "za": "South Africa", "ng": "Nigeria", "ma": "Morocco", "in": "India", "id": "Indonesia", "ph": "Philippines",
    "my": "Malaysia", "sg": "Singapore", "th": "Thailand", "vn": "Vietnam", "jp": "Japan", "kr": "South Korea",
    "tw": "Taiwan", "hk": "Hong Kong", "au": "Australia", "nz": "New Zealand", "ca": "Canada", "ua": "Ukraine",
}


@dataclass
class App:
    downloads: int
    ratings: int
    stars: float
    countries: int
    languages: int
    genre: str
    free: list      # [(rank, country)], best first
    grossing: list


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 profile-readme", "Accept-Language": "en"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as res:
                return res.read().decode()
        except OSError:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def _play(package):
    """(downloads, ratings, stars) of the Google Play page."""
    html = _get(f"https://play.google.com/store/apps/details?id={package}&hl=en&gl=us")
    installs = re.search(r'\["[\d,]+\+",\d+,(\d+)', html)
    rating = re.search(r'"ratingValue":"([\d.]+)","ratingCount":"(\d+)"', html)
    if not installs or not rating:
        raise SystemExit(f"{package}: Google Play changed its markup")
    return int(installs[1]), int(rating[2]), float(rating[1])


def _chart(kind, genre, app_id, pool, size):
    """[(rank, country)] where the app is in the chart; ties go to the country with more ratings."""
    def rank(country):
        feed = json.loads(_get(f"https://itunes.apple.com/{country}/rss/{kind}/limit=100/genre={genre}/json"))["feed"]
        ids = [e["id"]["attributes"]["im:id"] for e in feed.get("entry", [])]
        return (ids.index(app_id) + 1, country) if app_id in ids else None
    return sorted(filter(None, pool.map(rank, COUNTRIES)), key=lambda r: (r[0], -size.get(r[1], 0)))


def fetch(app_id, package, charts=True):
    with ThreadPoolExecutor(12) as pool:
        play = pool.submit(_play, package)
        found = pool.map(lambda c: (c, json.loads(_get(f"https://itunes.apple.com/lookup?id={app_id}&country={c}"))["results"]),
                         COUNTRIES)
        apps = {c: r[0] for c, r in found if r and r[0].get("userRatingCount")}
        downloads, play_ratings, play_stars = play.result()
        size = {c: a["userRatingCount"] for c, a in apps.items()}
        us = apps["us"]
        free, grossing = [_chart(kind, us["primaryGenreId"], app_id, pool, size) if charts else []
                          for kind in ("topfreeapplications", "topgrossingapplications")]
    ratings = play_ratings + sum(size.values())
    stars = play_ratings * play_stars + sum(size[c] * a["averageUserRating"] for c, a in apps.items())
    return App(downloads, ratings, stars / ratings, len(apps), len(us["languageCodesISO2A"]), us["primaryGenreName"],
               free, grossing)


def short(n):
    """1234567 -> 1.2M, always rounded down."""
    for unit, size in (("M", 10**6), ("K", 10**3)):
        if n >= size:
            whole, tenth = n // size, n * 10 // size % 10
            return f"{whole}.{tenth}{unit}" if whole < 10 and tenth else f"{whole}{unit}"
    return str(n)
