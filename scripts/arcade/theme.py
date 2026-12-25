"""Shared look: palette, monospace text and the terminal window every piece sits in."""
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
FG, DIM = "#e6edf3", "#8b949e"
GREEN, BLUE, PURPLE = "#3fb950", "#58a6ff", "#d2a8ff"
RED, YELLOW, ORANGE = "#ff7b72", "#e3b341", "#ffa657"

REDUCED_MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text(x, y, s, size=12, fill=FG, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def svg(w, h, label, body, css="", defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title>'
            f'<style>{css}{REDUCED_MOTION}</style><defs>{defs}</defs>{body}</svg>')


def window(w, h, title, bar=36):
    """Terminal chrome: rounded frame, title bar and the three buttons."""
    r = 4 if bar < 32 else 6
    cy = bar / 2 + 0.5
    dots = "".join(f'<circle cx="{16 + r + i * r * 3.3:.1f}" cy="{cy}" r="{r}" fill="{c}"/>'
                   for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
    return (f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
            f'<path d="M1 13a12 12 0 0 1 12-12h{w - 26}a12 12 0 0 1 12 12v{bar - 13}H1z" fill="{PANEL}"/>'
            f'<path d="M1 {bar}H{w - 1}" stroke="{BORDER}"/>{dots}'
            + text(w / 2, cy + 4, title, 12 if bar > 31 else 11, DIM, "middle"))


COMET_CSS = "@keyframes comet{to{stroke-dashoffset:-1000}}.comet{animation:comet 6s linear infinite}"


def comet(w, h, color, delay=0.0):
    """A light that runs around the frame."""
    return (f'<rect class="comet" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" pathLength="1000" '
            f'stroke-dasharray="110 890" style="animation-delay:-{delay}s"/>')
