"""The two companies: a mission card and a scoreboard each, with the live store figures."""
from concurrent.futures import ThreadPoolExecutor

from . import cards, stores
from . import sprites as s
from .theme import BLUE, YELLOW

SYMMETRY = ("6474446718", "club.symmetry.application")
SKILLION = ("6752905262", "app.skillion")

# From Skillion's own analytics: the App Store does not publish downloads or active users.
SKILLION_DOWNLOADS, SKILLION_IPHONE = 156_256, 34_073
SKILLION_MONTHLY, SKILLION_DAILY = "29.7K", "2.4K"


def _headline(app):
    return [(stores.short(app.downloads), "downloads"), (f"{app.stars:.1f}*", "rating"),
            (stores.short(app.ratings), "ratings")]


def _charts(app):
    rows = []
    if app.free:
        rank, country = app.free[0]
        rows.append((f"#{rank}", f"free fitness app in {stores.COUNTRIES[country]}"))
    for chart, name in ((app.free, "top 10 free"), (app.grossing, "top 10 grossing")):
        top = sum(rank <= 10 for rank, _ in chart)
        if top:
            rows.append((str(top), f"countries in the {name}"))
    return rows


def build():
    with ThreadPoolExecutor(2) as pool:
        symmetry, skillion = pool.submit(stores.fetch, *SYMMETRY), pool.submit(stores.fetch, *SKILLION, charts=False)
        sym, ski = symmetry.result(), skillion.result()
    ski.downloads = max(SKILLION_DOWNLOADS, ski.downloads + SKILLION_IPHONE)
    return {
        "card-symmetry": cards.project(
            "~/now/symmetry", "SYMMETRY", s.DUMBBELL, BLUE,
            ["Product Engineer on a fitness app.", "Django backend, Flutter app,", "monetization and analytics."],
            _headline(sym), "Django · Flutter · RevenueCat · PostHog", 1.4, True),
        "card-skillion": cards.project(
            "~/now/skillion", "SKILLION", s.TROPHY, YELLOW,
            ["Founding Engineer. An app that turns", "your habits into a game, with paying", "subscribers and no need for signal."],
            _headline(ski), "Flutter · Drift · Riverpod · Supabase", 1.6, True, 3),
        "scores-symmetry": cards.scoreboard("~/scores/symmetry", BLUE, [
            *_charts(sym),
            ("16X", "faster user search, 437 to 27 ms"),
            ("85MS", "p95 of the ranking API I built"),
        ]),
        "scores-skillion": cards.scoreboard("~/scores/skillion", YELLOW, [
            (SKILLION_MONTHLY, "active users in 28 days"),
            (SKILLION_DAILY, "people playing every day"),
            (str(ski.countries), "countries with App Store ratings"),
            ("VPS", "own backend, built and run by me"),
            ("30", "sync bugs closed, a test for each"),
        ], 2),
    }
