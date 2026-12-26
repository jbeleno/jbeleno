"""Pixel-art sprites. Each card sprite is a list of 14x14 frames."""
from .theme import BLUE, DIM, FG, GREEN, ORANGE, PURPLE, RED, YELLOW

COLORS = {"g": GREEN, "b": BLUE, "p": PURPLE, "r": RED, "y": YELLOW, "o": ORANGE,
          "w": FG, "d": DIM, "k": "#21262d", "n": "#a5673f", "G": "#238636", "B": "#1f6feb"}


def _art(s):
    return s.split()


INVADER_A = _art("""
..X.....X.. ...X...X... ..XXXXXXX.. .XX.XXX.XX.
XXXXXXXXXXX X.XXXXXXX.X X.X.....X.X ...XX.XX...""")
INVADER_B = _art("""
..X.....X.. X..X...X..X X.XXXXXXX.X XXX.XXX.XXX
XXXXXXXXXXX .XXXXXXXXX. ..X.....X.. .X.......X.""")
SHIP = _art(".....X..... ....XXX.... ....XXX.... .XXXXXXXXX. XXXXXXXXXXX XXXXXXXXXXX")
BOOM = _art("X...X...X .X..X..X. ..X...X.. XX.....XX ..X...X.. .X..X..X. X...X...X")

NOTCH = [_art(f"""
.............. .dddddddddddd. {top} .dBBBBBBBBBBd. .dbBBBBBBBBbd. .dbbBBBBBBbbd.
.dbbbBBBBbbbd. .dbbbbbbbbbbd. .dbbbbbbbbbbd. .dddddddddddd. wwwwwwwwwwwwww .dddddddddddd.
.............. ..............""") for top in [".dBBBkkkkBBBd."]] + [_art(f"""
.............. .dddddddddddd. .dkkkkkkkkkkd. .dkppkk{a}kkkkd. .dkppkk{b}k{a}kkd. .dkppkk{c}k{b}kkd.
.dkkkkkkkkkkd. .dbkkkkkkkkbd. .dbbbbbbbbbbd. .dddddddddddd. wwwwwwwwwwwwww .dddddddddddd.
.............. ..............""") for a, b, c in [("k", "g", "g"), ("g", "g", "g"), ("k", "k", "g")]]

CAR = [_art(f"""
.............. .............. .............. ....rrrrrr.... ...rbbrbbbr...
..rrbbrbbbrr.. .rrrrrrrrrrrr. yrrrrrrrrrrrrw rrrrrrrrrrrrrr .kkkrrrrrkkkr.
.{a}.....{a}.. ..k.......k... .............. {road}""") for a, road in
    [("kdk", "ww..www..www.."), ("kwk", "..www..www..ww")]]

TOWER = [_art(f"""
......r....... ......d....... ..bbbbbbbbb... ..b{a}b{c}b{a}... ..b{a}b{c}b{a}...
..bbbbbbbbb... ..b{c}b{a}b{a}... ..b{c}b{a}b{a}... ..bbbbbbbbb... ..b{a}b{a}b{c}...
..b{a}b{a}b{c}... ..bbbbbbbbb... ..bbbnnnbbb.gg ggggnnnggggggg""") for a, c in [("yy", "kk"), ("kk", "yy")]]
TOWER = [[(r + "." * 14)[:14] for r in f] for f in TOWER]

PIN = [_art(f"""
.............. .....bbbb..... ....bbbbbb.... ...bbbwwbbb... ...bbwwwwbb... ...bbwwwwbb...
...bbbwwbbb... ....bbbbbb.... .....bbbb..... ..{c}...bb...{c}.. .{c}..{b}.bb.{b}..{c}. .{c}...{a}{a}{a}{a}...{c}.
..{c}{c}......{c}{c}.. ....{c}{c}{c}{c}{c}{c}....""") for a, b, c in [("g", "k", "k"), ("d", "g", "k"), ("k", "d", "g"), ("k", "k", "d")]]

CUPCAKE = [_art(f"""
......rr...... .....rrr...... ......pp...... ....pppppp.... ...p{a}ppp{b}pp...
..pppppppppp.. ..pp{b}ppp{a}ppp.. .pppppppppppp. .pwpwpwpwpwpw. ..nnonnonnon..
..nnonnonnon.. ...nonnonno... ...nonnonno... ....nnnnnn....""") for a, b in [("y", "b"), ("b", "y")]]

BRANCH = [_art(f"""
..gg.......... .g{a}{a}g......... .g{a}{a}g....pp... ..gg....p{b}{b}p.. ..dd....p{b}{b}p..
..dd.....pp... ..dd.....dd... ..dd....dd.... ..dddddddd.... ..ddddddd.....
..dd.......... ..gg.......... .g{a}{a}g......... ..gg..........""") for a, b in [("k", "w"), ("w", "k")]]

LETTUCE = [
    _art(""".............. .............. .............. .............. .............. ..............
.............. ......g....... .....gGg...... ......G....... ......G....... .nnnnnnnnnnnn.
..nnnnnnnnnn.. ...bbbbbbbb..."""),
    _art(""".............. .............. .............. .............. ......g....... .....ggg......
...gggGggg.... ..ggGgGgGgg... ...ggGGGgg.... ....gGGGg..... ......G....... .nnnnnnnnnnnn.
..nnnnnnnnnn.. ...bbbbbbbb..."""),
    _art(""".............. .....gggg..... ...ggGggGgg... ..gGgggggGggg. .gggGggGgggGg. .gGggGgGGggGg.
gggGggGGggGggg gGggGgGGgGggGg .ggGgGGGGgGgg. ..ggGGGGGGgg.. ....GGGGGG.... .nnnnnnnnnnnn.
..nnnnnnnnnn.. ...bbbbbbbb...""")]

ROBOT = [_art(f"""
......{a}....... ......d....... ..oooooooooo.. .oookkkkkkooo. .ookkkkkkkkoo. .ook{e}kk{e}koo.
.ook{e}kk{e}koo. .ookkkkkkkkoo. .oookwwwwkooo. ..oooooooooo.. .....dddd..... ..oooooooooo..
..oo{a}o{b}o{a}ooo.. ..oooooooooo..""") for a, b, e in [("g", "r", "kk"), ("r", "g", "gg"), ("g", "r", "gg"), ("r", "g", "gg")]]

DUMBBELL = [
    _art(""".............. .............. .............. ..bb......bb.. .bbb......bbb. .bBb......bBb.
bbBb......bBbb bbBbddddddbBbb bbBbddddddbBbb bbBb......bBbb .bBb......bBb. .bbb......bbb.
..bb......bb.. .............."""),
    _art(""".............. ..bb......bb.. .bbb......bbb. .bBb......bBb. bbBb......bBbb bbBbddddddbBbb
bbBbddddddbBbb bbBb......bBbb .bBb......bBb. .bbb......bbb. ..bb......bb.. ..............
...y..yy..y... ..............""")]

TROPHY = [_art(f"""
.............. ..yyyyyyyyyy.. .yyy{a}yyyyyyyy. y.yy{a}yyyyyyy.y y.yy{a}yyyyyyy.y .yyyyyyyyyyyy.
...yyyyyyyy... ....yyyyyy.... .....yyyy..... ......yy...... ......yy......
....pppppp.... ...pppppppp... ..............""") for a in "wy"]
