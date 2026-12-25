"""Pixel art: a 5x7 font and sprites, drawn as paths so no web font is needed."""
_FONT = """
A .XXX. X...X X...X XXXXX X...X X...X X...X
B XXXX. X...X X...X XXXX. X...X X...X XXXX.
C .XXX. X...X X.... X.... X.... X...X .XXX.
D XXXX. X...X X...X X...X X...X X...X XXXX.
E XXXXX X.... X.... XXXX. X.... X.... XXXXX
F XXXXX X.... X.... XXXX. X.... X.... X....
G .XXX. X...X X.... X.XXX X...X X...X .XXXX
H X...X X...X X...X XXXXX X...X X...X X...X
I XXXXX ..X.. ..X.. ..X.. ..X.. ..X.. XXXXX
J ..XXX ...X. ...X. ...X. ...X. X..X. .XX..
K X...X X..X. X.X.. XX... X.X.. X..X. X...X
L X.... X.... X.... X.... X.... X.... XXXXX
M X...X XX.XX X.X.X X.X.X X...X X...X X...X
N X...X XX..X X.X.X X..XX X...X X...X X...X
O .XXX. X...X X...X X...X X...X X...X .XXX.
P XXXX. X...X X...X XXXX. X.... X.... X....
Q .XXX. X...X X...X X...X X.X.X X..X. .XX.X
R XXXX. X...X X...X XXXX. X.X.. X..X. X...X
S .XXXX X.... X.... .XXX. ....X ....X XXXX.
T XXXXX ..X.. ..X.. ..X.. ..X.. ..X.. ..X..
U X...X X...X X...X X...X X...X X...X .XXX.
V X...X X...X X...X X...X X...X .X.X. ..X..
W X...X X...X X...X X.X.X X.X.X XX.XX X...X
X X...X X...X .X.X. ..X.. .X.X. X...X X...X
Y X...X X...X .X.X. ..X.. ..X.. ..X.. ..X..
Z XXXXX ....X ...X. ..X.. .X... X.... XXXXX
0 .XXX. X...X X..XX X.X.X XX..X X...X .XXX.
1 ..X.. .XX.. ..X.. ..X.. ..X.. ..X.. .XXX.
2 .XXX. X...X ....X ...X. ..X.. .X... XXXXX
3 XXXXX ...X. ..X.. ...X. ....X X...X .XXX.
4 ...X. ..XX. .X.X. X..X. XXXXX ...X. ...X.
5 XXXXX X.... XXXX. ....X ....X X...X .XXX.
6 ..XX. .X... X.... XXXX. X...X X...X .XXX.
7 XXXXX ....X ...X. ..X.. .X... .X... .X...
8 .XXX. X...X X...X .XXX. X...X X...X .XXX.
9 .XXX. X...X X...X .XXXX ....X ...X. .XX..
. ..... ..... ..... ..... ..... .XX.. .XX..
, ..... ..... ..... ..... .XX.. ..X.. .X...
! ..X.. ..X.. ..X.. ..X.. ..X.. ..... ..X..
? .XXX. X...X ....X ...X. ..X.. ..... ..X..
: ..... .XX.. .XX.. ..... .XX.. .XX.. .....
- ..... ..... ..... XXXXX ..... ..... .....
+ ..... ..X.. ..X.. XXXXX ..X.. ..X.. .....
/ ....X ....X ...X. ..X.. .X... X.... X....
% XX..X XX..X ...X. ..X.. .X... X..XX X..XX
~ ..... ..... .X..X X.XX. ..... ..... .....
# .X.X. .X.X. XXXXX .X.X. XXXXX .X.X. .X.X.
* ..X.. ..X.. XXXXX .XXX. .XXX. XX.XX X...X
"""
GLYPHS = {ln[0]: ln.split()[1:] for ln in _FONT.strip().splitlines()}
GLYPHS[" "] = ["....."] * 7
_MARKS = {"Ú": ("U", ["...X.", "..X.."]), "Ñ": ("N", [".XX.X", "X.XX."])}


def _runs(rows, px, x0, y0, match):
    d = []
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            if row[i] != match:
                i += 1
                continue
            k = i
            while k < len(row) and row[k] == match:
                k += 1
            w = (k - i) * px
            d.append(f"M{x0 + i * px:g} {y0 + j * px:g}h{w:g}v{px:g}h-{w:g}z")
            i = k
    return "".join(d)


def mono(rows, px, color, x=0, y=0):
    return f'<path fill="{color}" d="{_runs(rows, px, x, y, "X")}"/>'


def sprite(rows, px, colors, x=0, y=0):
    """`colors` maps each character of the art to a colour; '.' is transparent."""
    used = sorted({ch for row in rows for ch in row} - {"."})
    return "".join(f'<path fill="{colors[ch]}" d="{_runs(rows, px, x, y, ch)}"/>' for ch in used)


def width(s, px):
    return (len(s) * 6 - 1) * px


def glyph_path(ch, px, x, y):
    if ch in _MARKS:
        base, mark = _MARKS[ch]
        return _runs(mark, px, x, y - 3 * px, "X") + _runs(GLYPHS[base], px, x, y, "X")
    return _runs(GLYPHS[ch], px, x, y, "X")


def words(s, px, color, x, y, anchor="start"):
    if anchor == "middle":
        x -= width(s, px) / 2
    elif anchor == "end":
        x -= width(s, px)
    d = "".join(glyph_path(ch, px, x + i * 6 * px, y) for i, ch in enumerate(s))
    return f'<path fill="{color}" d="{d}"/>'
