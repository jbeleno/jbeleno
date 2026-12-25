"""Hero: pixel name, rotating role and a looping wave of production bugs."""
from .pixel import glyph_path, mono, width, words
from .sprites import BOOM, INVADER_A, INVADER_B, SHIP
from .theme import (BLUE, BORDER, DIM, FG, GREEN, ORANGE, PURPLE, RED, YELLOW, svg, text, window)

W, H = 860, 430
T = 16.0  # the game loop, in seconds: every SMIL animation shares it
NAME = "JESÚS BELEÑO"
ROLES = ["backend engineer", "flutter developer", "applied AI builder", "prod bug hunter"]
BUGS = [["NullPointer", "N+1 query", "CORS", "OOM", "race cond."],
        ["HTTP 500", "flaky test", "mem leak", "deadlock", "tz bug"]]
COLS = [190, 320, 450, 580, 710]
ROWS = [232, 286]
ORDER = [(1, 2), (1, 0), (1, 4), (1, 1), (1, 3), (0, 3), (0, 1), (0, 4), (0, 0), (0, 2)]
PX = 3
SHIP_Y = H - 40
FIRST_SHOT, SHOT, MOVE, FLY = 1.0, 0.95, 0.32, 0.28


def anim(attr, frames, mode="linear"):
    if mode == "linear" and frames[-1][0] < T:
        frames = [*frames, (T, frames[-1][1])]
    times = ";".join(f"{t / T:.4f}" for t, _ in frames)
    vals = ";".join(f"{v:g}" for _, v in frames)
    return (f'<animate attributeName="{attr}" dur="{T}s" repeatCount="indefinite" calcMode="{mode}" '
            f'keyTimes="{times}" values="{vals}"/>')


def visible(start, end=T):
    frames = [(0.0, 1 if start <= 0 else 0)]
    if start > 0:
        frames.append((start, 1))
    if end < T:
        frames.append((end, 0))
    return anim("opacity", frames, "discrete")


def _name():
    px, y = 9, 76
    x0 = (W - width(NAME, px)) / 2
    shadow, front = [], []
    for i, ch in enumerate(NAME):
        d = glyph_path(ch, px, x0 + i * 6 * px, y)
        style = f'class="bob" style="animation-delay:{i * 0.12:.2f}s"'
        shadow.append(f'<path {style} d="{d}"/>')
        front.append(f'<path {style} d="{d}"/>')
    return (f'<g fill="{PURPLE}" opacity=".35" transform="translate(5 5)">{"".join(shadow)}</g>'
            f'<g fill="url(#ink)">{"".join(front)}</g>')


def _roles():
    """Types each role and swaps to the next one; widths are in monospace characters."""
    each, n, cw, x, y = 3.0, len(ROLES), 10.8, 346, 178
    total = each * n
    out = [text(x - 24, y, "❯", 18, GREEN, extra='font-weight="bold"')]
    defs = []
    for i, role in enumerate(ROLES):
        t0, steps = i * each, len(role)
        frames = [(0.0, 0.0)] + [(t0 + 0.05 + 0.055 * k, (k + 1) * cw) for k in range(steps)]
        frames.append((t0 + each - 0.15, 0.0))
        times = ";".join(f"{t / total:.4f}" for t, _ in frames)
        widths = ";".join(f"{v:g}" for _, v in frames)
        cursor = ";".join(f"{x + v:g}" for _, v in frames)
        head = f'dur="{total}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{times}"'
        defs.append(f'<clipPath id="r{i}"><rect x="{x}" y="{y - 20}" height="28" width="{0 if i else steps * cw:g}">'
                    f'<animate attributeName="width" {head} values="{widths}"/></rect></clipPath>')
        out.append(f'<g clip-path="url(#r{i})">'
                   + text(x, y, role, 18, FG, extra=f'textLength="{steps * cw:g}"') + "</g>")
        shown = ("0;1;0" if i else "1;1;0")
        out.append(f'<rect x="{x}" y="{y - 15}" width="9" height="19" fill="{GREEN}" opacity="0">'
                   f'<animate attributeName="x" {head} values="{cursor}"/>'
                   f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
                   f'keyTimes="0;{max(t0 / total, 0.0001):.4f};{min((t0 + each) / total, 0.9999):.4f}" values="{shown}"/></rect>')
    return "".join(out), "".join(defs)


def _stars():
    spots = [(48, 60), (90, 150), (130, 320), (230, 200), (262, 345), (392, 212), (512, 340), (640, 205),
             (655, 330), (772, 226), (800, 70), (822, 170), (820, 330), (52, 260), (742, 372), (330, 376)]
    return "".join(f'<circle class="tw" cx="{x}" cy="{y}" r="1.5" fill="{DIM}" style="animation-delay:-{i * 0.37:.2f}s"/>'
                   for i, (x, y) in enumerate(spots))


def _game():
    out = [f'<path d="M20 202H{W - 20}" stroke="{BORDER}" stroke-dasharray="4 6"/>']
    death = {pos: FIRST_SHOT + i * SHOT + MOVE + FLY for i, pos in enumerate(ORDER)}
    half = 11 * PX / 2
    for r, y in enumerate(ROWS):
        for c, cx in enumerate(COLS):
            color, dead = [PURPLE, RED][r], death[(r, c)]
            out.append(f'<g>{visible(0, dead)}<g class="fa">{mono(INVADER_A, PX, color, cx - half, y)}</g>'
                       f'<g class="fb">{mono(INVADER_B, PX, color, cx - half, y)}</g>'
                       + text(cx, y + 38, BUGS[r][c], 11, DIM, "middle") + "</g>")
            out.append(f'<g opacity="0">{visible(dead, dead + 0.3)}{mono(BOOM, PX, YELLOW, cx - 13.5, y)}</g>')

    path, prev = [(0.0, W / 2)], W / 2
    for i, (r, c) in enumerate(ORDER):
        start = FIRST_SHOT + i * SHOT
        fire = start + MOVE
        path += [(start, prev), (fire, COLS[c])]
        prev = COLS[c]
        out.append(f'<rect x="{COLS[c] - 1.5}" width="3" height="11" fill="{YELLOW}" y="{SHIP_Y - 10}" opacity="0">'
                   f'{anim("y", [(0.0, SHIP_Y - 10), (fire, SHIP_Y - 10), (fire + FLY, ROWS[r] + 16)])}'
                   f'{visible(fire, fire + FLY)}</rect>')
    done = FIRST_SHOT + len(ORDER) * SHOT
    path += [(done + 0.3, prev), (done + 1.2, W / 2), (T, W / 2)]
    out.append(f'<g transform="translate({W / 2 - half:g} {SHIP_Y})"><animateTransform attributeName="transform" '
               f'type="translate" dur="{T}s" repeatCount="indefinite" '
               f'keyTimes="{";".join(f"{t / T:.4f}" for t, _ in path)}" '
               f'values="{";".join(f"{x - half:g} {SHIP_Y}" for _, x in path)}"/>{mono(SHIP, PX, GREEN)}</g>')

    kills = [death[pos] for pos in ORDER]
    for left in range(11):
        on = 0 if left == 10 else kills[9 - left]
        off = T if left == 0 else kills[10 - left]
        out.append(f'<g opacity="{int(left == 10)}">{visible(on, off)}'
                   + words(f"{left:02d}", 2, ORANGE if left else GREEN, W - 28, 214, "end") + "</g>")
    out.append(text(W - 58, 226, "bugs in prod", 11, DIM, "end"))
    out.append(text(28, 226, "./fix-bugs --env=production", 11, DIM))
    out.append(f'<g opacity="0">{visible(done + 0.4)}{words("ALL BUGS FIXED", 4, GREEN, W / 2, 268, "middle")}'
               + text(W / 2, 326, "deploy successful · 0 errors · go touch grass", 14, DIM, "middle") + "</g>")
    return "".join(out)


def build():
    roles, defs = _roles()
    defs += (f'<linearGradient id="ink" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0" spreadMethod="repeat">'
             + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in
                       [(0, GREEN), (.33, BLUE), (.66, PURPLE), (1, GREEN)])
             + f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W} 0" '
               f'dur="8s" repeatCount="indefinite"/></linearGradient>')
    css = ("@keyframes bob{0%,60%,100%{transform:none}30%{transform:translateY(-7px)}}"
           ".bob{animation:bob 2.6s ease-in-out infinite}"
           "@keyframes tw{50%{opacity:.15}}.tw{animation:tw 2.4s infinite}"
           "@keyframes on{0%,50%{opacity:1}50.01%,100%{opacity:0}}"
           ".fa{animation:on 1s infinite}.fb{opacity:0;animation:on 1s -.5s infinite}")
    label = "Jesús Beleño: backend, mobile and applied AI. A pixel ship shoots down ten production bugs."
    return svg(W, H, label, window(W, H, "jesus@neiva: ~/prod") + _stars() + _name() + roles + _game(), css, defs)
