"""410px cards: missions, projects, stack, demos, section titles and the closing button.

They sit two per row on desktop and wrap to one per row on a phone.
"""
import re
from pathlib import Path

from .pixel import mono, sprite, width, words
from .sprites import COLORS, INVADER_A, INVADER_B
from .theme import (BG, BORDER, COMET_CSS, DIM, FG, GREEN, PANEL, YELLOW, comet, svg, text, window)

W = 410
ICONS = Path(__file__).parent / "icons"
BLINK = "@keyframes blink{0%,50%{opacity:1}50.01%,100%{opacity:0}}"


def _frames(frames, px, x, y, seconds):
    """Shows the frames one after another; the last one stays when motion is off."""
    n, out = len(frames), []
    step = 100 / n
    css = f"@keyframes fr{{0%,{step:.2f}%{{opacity:1}}{step + .01:.2f}%,100%{{opacity:0}}}}"
    for i, rows in enumerate(frames):
        out.append(f'<g opacity="{int(i == n - 1)}" style="animation:fr {seconds}s {i * seconds / n - seconds:.2f}s infinite">'
                   f'{sprite(rows, px, COLORS, x, y)}</g>')
    return "".join(out), css


def project(path, title, frames, color, lines, metrics, stack, seconds=1.2, live=False, delay=0.0):
    h = 216
    art, art_css = _frames(frames, 6, 21, 47, seconds)
    body = [window(W, h, path, 28), comet(W, h, color, delay),
            f'<rect x="14" y="40" width="98" height="98" rx="6" fill="{PANEL}" stroke="{BORDER}"/>', art,
            words(title, 2, color, 126, 44)]
    if live:
        body.append(f'<circle cx="{W - 48}" cy="14.5" r="3.5" fill="{GREEN}" style="animation:blink 1.4s infinite"/>'
                    + text(W - 40, 18.5, "LIVE", 10, GREEN))
    body += [text(126, 78 + i * 17, ln, 12, FG) for i, ln in enumerate(lines)]
    slot = (W - 28) / len(metrics)
    for i, (value, label) in enumerate(metrics):
        cx = 14 + slot * (i + .5)
        body += [words(value, 2, YELLOW, cx, 151, "middle"), text(cx, 179, label, 10, DIM, "middle")]
    body += [f'<path d="M14 188H{W - 14}" stroke="{BORDER}" stroke-dasharray="3 5"/>',
             text(W / 2, 204, stack, 10.5, DIM, "middle")]
    label = f"{title.title()}: {' '.join(lines)} " + ", ".join(f"{v} {n}" for v, n in metrics).replace("*", "★") + f". {stack}"
    return svg(W, h, label, "".join(body), COMET_CSS + BLINK + art_css)


def _icon(name, x, y, size):
    d = re.search(r'<path d="([^"]+)"', (ICONS / f"{name}.svg").read_text()).group(1)
    return f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" d="{d}"/>'


def stack(path, title, color, items, delay=0.0):
    """Six inventory slots with a cursor that walks over them."""
    h, slot, gap, x0 = 128, 56, 9.2, 14
    body = [window(W, h, path, 28), words(title, 2, color, 14, 38)]
    for i, (icon, name) in enumerate(items):
        x = x0 + i * (slot + gap)
        body.append(f'<rect x="{x:g}" y="60" width="{slot}" height="42" rx="6" fill="{PANEL}" stroke="{BORDER}"/>'
                    f'<g fill="{FG}">{_icon(icon, x + 16, 69, 24)}</g>'
                    + text(x + slot / 2, 116, name, 9.5, DIM, "middle"))
    stops = "".join(f"{i * 100 / 6:.2f}%,{(i + 1) * 100 / 6 - .01:.2f}%{{transform:translateX({i * (slot + gap):.1f}px)}}"
                    for i in range(6))
    body.append(f'<rect x="{x0}" y="60" width="{slot}" height="42" rx="6" fill="{color}" fill-opacity=".16" '
                f'stroke="{color}" stroke-width="2" style="animation:pick 4.8s -{delay}s infinite"/>')
    label = f"{title.title()}: " + ", ".join(n for _, n in items)
    return svg(W, h, label, "".join(body), f"@keyframes pick{{{stops}}}")


def scoreboard(path, color, rows, delay=0.0):
    """An arcade ranking: position, pixel figure and what it means."""
    h, step = 48 + 27 * len(rows), 27
    body = [window(W, h, path, 28), comet(W, h, color, delay)]
    stops = "".join(f"{i * 100 / len(rows):.2f}%,{(i + 1) * 100 / len(rows) - .01:.2f}%{{transform:translateY({i * step}px)}}"
                    for i in range(len(rows)))
    body.append(f'<rect x="10" y="36" width="{W - 20}" height="{step}" rx="5" fill="{color}" fill-opacity=".14" '
                f'style="animation:row {len(rows) * 1.2:g}s -{delay}s infinite"/>')
    for i, ((value, label), place) in enumerate(zip(rows, ["1ST", "2ND", "3RD", "4TH", "5TH"], strict=False)):
        y = 42 + i * step
        body += [words(place, 2, DIM, 20, y), words(value, 2, color, 72, y),
                 text(142, y + 11.5, label, 12, FG)]
    label = "High scores: " + "; ".join(f"{v} {n}" for v, n in rows)
    return svg(W, h, label, "".join(body), COMET_CSS + f"@keyframes row{{{stops}}}")


def heading(title, color):
    h, px = 44, 3
    half = width(title, px) / 2
    plate = half + 62
    body = [f'<rect x="{W / 2 - plate:g}" y="1" width="{2 * plate:g}" height="{h - 2}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
            words(title, px, color, W / 2, 12, "middle")]
    for x in (W / 2 - half - 44, W / 2 + half + 22):
        body += [f'<g style="animation:blink 1s infinite">{mono(INVADER_A, 2, color, x, 14)}</g>',
                 f'<g opacity="0" style="animation:blink 1s -.5s infinite">{mono(INVADER_B, 2, color, x, 14)}</g>']
    return svg(W, h, title.title(), "".join(body), BLINK)


def cartridge(title, sub, color, delay=0.0):
    w, h = 200, 92
    body = [window(w, h, "", 24), comet(w, h, color, delay), words(title, 2, color, w / 2, 38, "middle"),
            text(w / 2, 68, sub, 10.5, FG, "middle"),
            f'<g style="animation:blink 1.2s infinite">{text(w / 2, 83, "▶ play", 10, GREEN, "middle")}</g>']
    return svg(w, h, f"{title.title()}: {sub}", "".join(body), COMET_CSS + BLINK)


def continue_button():
    h = 132
    body = [window(W, h, "jesus@neiva: ~/contact", 28), comet(W, h, YELLOW),
            words("CONTINUE?", 3, FG, 48, 48)]
    for n in range(10):
        body.append(f'<g opacity="{int(n == 9)}" style="animation:digit 10s {9 - n - 10}s infinite">'
                    f'{words(str(n), 6, YELLOW, 300, 40)}</g>')
    body.append(f'<g style="animation:blink 1.2s infinite">{words("INSERT COIN", 2, GREEN, 48, 88)}</g>')
    body.append(text(W / 2, 120, "talk to me on LinkedIn", 11, DIM, "middle"))
    css = BLINK + COMET_CSS + "@keyframes digit{0%,10%{opacity:1}10.01%,100%{opacity:0}}"
    return svg(W, h, "Continue? Insert coin: talk to me on LinkedIn", "".join(body), css)
