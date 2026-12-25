"""Commit City: one building per week of the public contribution calendar."""
import datetime as dt
import random
import re
import urllib.request

from .pixel import mono, words
from .sprites import INVADER_A, INVADER_B
from .theme import (BLUE, BORDER, DIM, GREEN, ORANGE, PURPLE, RED, YELLOW, svg, text, window)

W, H = 860, 360
GROUND, TALLEST = H - 46, 168
SLOT, WIDE = 15.2, 13


def fetch(user):
    """({date: count}, yearly total) as the public profile shows them."""
    req = urllib.request.Request(f"https://github.com/users/{user}/contributions",
                                 headers={"User-Agent": "profile-readme", "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as res:
        html = res.read().decode()
    dates = {m[2]: m[1] for m in re.finditer(r'data-date="([\d-]+)" id="([\w-]+)"', html)}
    tips = re.findall(r'<tool-tip[^>]*?for="([\w-]+)"[^>]*>\s*(No|[\d,]+) contribution', html)
    days = {dt.date.fromisoformat(dates[i]): 0 if n == "No" else int(n.replace(",", "")) for i, n in tips if i in dates}
    total = re.search(r"([\d,]+)\s+contributions\s+in the last year", html)
    if len(days) < 350 or not total:
        raise SystemExit(f"only {len(days)} days found: GitHub changed the calendar markup")
    return dict(sorted(days.items())), int(total[1].replace(",", ""))


def streaks(days):
    best = run = 0
    for n in days.values():
        run = run + 1 if n else 0
        best = max(best, run)
    counts = list(days.values())
    if counts and counts[-1] == 0:  # today is not over yet
        counts.pop()
    current = 0
    for n in reversed(counts):
        if not n:
            break
        current += 1
    return current, best


def _weeks(days):
    weeks = {}
    for day, n in days.items():
        weeks.setdefault(day - dt.timedelta(days=(day.weekday() + 1) % 7), []).append(n)
    return list(weeks.items())


def _building(i, x, height, color, rng):
    top = GROUND - height
    out = [f'<rect x="{x:g}" y="{top:g}" width="{WIDE}" height="{height:g}" fill="#161b22" stroke="{color}" stroke-opacity=".55"/>']
    y = top + 5
    while y < GROUND - 5:
        for k in range(3):
            lit = rng.random()
            if lit < .62:
                cls = ' class="w"' if lit < .16 else ""
                delay = f' style="animation-delay:-{rng.random() * 7:.1f}s"' if cls else ""
                out.append(f'<rect{cls}{delay} x="{x + 2 + k * 3.4:.1f}" y="{y:g}" width="2.2" height="3" '
                           f'fill="{YELLOW if lit < .5 else color}"/>')
        y += 7
    return f'<g class="rise" style="animation-delay:{i * .03:.2f}s">{"".join(out)}</g>'


def build(days, year_total):
    rng = random.Random(7)
    weeks = _weeks(days)[-53:]
    peak = max(sum(n) for _, n in weeks) or 1
    x0 = (W - SLOT * len(weeks)) / 2
    out = [window(W, H, "jesus@neiva: ~/commit-city")]

    out += [f'<circle class="tw" cx="{rng.randint(20, W - 20)}" cy="{rng.randint(105, 250)}" r="1.2" fill="{DIM}" '
            f'style="animation-delay:-{rng.random() * 3:.1f}s"/>' for _ in range(40)]
    for name, a, b, c in [("u1", INVADER_A, INVADER_B, PURPLE), ("u2", INVADER_A, INVADER_B, RED)]:
        out.append(f'<g class="{name}"><g class="fa">{mono(a, 2, c)}</g><g class="fb">{mono(b, 2, c)}</g></g>')

    month, tallest = None, max(range(len(weeks)), key=lambda i: sum(weeks[i][1]))
    for i, (start, counts) in enumerate(weeks):
        x, total = x0 + i * SLOT, sum(counts)
        height = 4 if not total else 14 + (TALLEST - 14) * (total / peak) ** .6
        out.append(_building(i, x, round(height), [BLUE, PURPLE, GREEN][i % 3], rng))
        if i == tallest:
            tip = GROUND - round(height)
            out.append(f'<path d="M{x + 6.5:g} {tip}v-12" stroke="{DIM}"/>'
                       f'<circle class="beacon" cx="{x + 6.5:g}" cy="{tip - 13}" r="2.5" fill="{RED}"/>')
        if start.month != month and start.day <= 7 and i < len(weeks) - 1:
            out.append(text(f"{x:g}", H - 12, start.strftime("%b").lower(), 11, DIM))
        month = start.month

    road = GROUND + 9
    out.append(f'<path d="M14 {GROUND}H{W - 14}" stroke="{BORDER}" stroke-width="2"/>'
               f'<path d="M14 {road + 4}H{W - 14}" stroke="{DIM}" stroke-opacity=".5" stroke-dasharray="8 10"/>')
    for k, (color, secs) in enumerate([(ORANGE, 11), (GREEN, 15), (BLUE, 19)]):
        out.append(f'<g class="car" style="animation-duration:{secs}s;animation-delay:-{k * 5}s">'
                   f'<path fill="{color}" d="M0 {road - 1}h3v-3h8v3h3v4H0z"/>'
                   f'<path fill="{YELLOW}" d="M14 {road}h2v2h-2z"/></g>')

    current, best = streaks(days)
    hud = [(f"{year_total:,}", "contributions / year", GREEN), (str(current), "day streak", ORANGE),
           (str(best), "longest streak", PURPLE), (str(max(days.values())), "best day", BLUE)]
    for i, (value, label, color) in enumerate(hud):
        cx = 28 + (W - 56) / 4 * (i + .5)
        out += [words(value, 4, color, cx, 50, "middle"), text(cx, 96, label, 12, DIM, "middle")]

    css = ("@keyframes rise{from{transform:scaleY(0)}}"
           f".rise{{transform-origin:0 {GROUND}px;animation:rise .7s cubic-bezier(.2,1.4,.4,1) backwards}}"
           "@keyframes w{0%,70%{opacity:1}71%,100%{opacity:.12}}.w{animation:w 7s steps(1) infinite}"
           "@keyframes tw{50%{opacity:.15}}.tw{animation:tw 3s infinite}.beacon{animation:tw 1.2s infinite}"
           "@keyframes on{0%,50%{opacity:1}50.01%,100%{opacity:0}}"
           ".fa{animation:on 1s infinite}.fb{opacity:0;animation:on 1s -.5s infinite}"
           f"@keyframes car{{from{{transform:translateX(14px)}}to{{transform:translateX({W - 32}px)}}}}"
           ".car{animation:car 12s linear infinite}"
           f"@keyframes fly{{0%{{transform:translate(20px,122px)}}25%{{transform:translate({W * .27:.0f}px,136px)}}"
           f"50%{{transform:translate({W * .5:.0f}px,118px)}}75%{{transform:translate({W * .73:.0f}px,134px)}}"
           f"100%{{transform:translate({W - 44}px,120px)}}}}"
           ".u1{animation:fly 17s ease-in-out infinite alternate}.u2{animation:fly 23s -9s ease-in-out infinite alternate-reverse}")
    label = (f"Commit City, a skyline with one building per week: {year_total:,} contributions in the last year, "
             f"{current} day streak, longest streak {best} days")
    return svg(W, H, label, "".join(out), css)
