#!/usr/bin/env python3
"""Workshop-and-timeline pixel banner for Awesome Craft VideoGen. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.sweep{animation:sweep 2.8s steps(4) infinite}
@keyframes sweep{0%,100%{opacity:.25}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#e8e4dc"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


wall = ["#101418", "#141c24", "#182028", "#1c2630", "#22303a", "#283640", "#2e3c48"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0c1014")
r(0, 28, W, 1, "#3a4a58")

title = "CRAFT VIDEOGEN"
tx, ty = 20, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8e4dc")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#7ec8c0", "#d4a574", "#8fbf90", "#7ea8b8"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#3a4a58")
r(2, 28, 96, 5, "#12181e")
r(2, 28, 96, 1, "#5a6a78")

# Left: a short film strip of frames
r(6, 13, 18, 13, "#152026")
r(6, 13, 18, 1, "#7ec8c0")
for i, x in enumerate((8, 13, 18)):
    r(x, 16, 4, 6, "#0e161c")
    col = ["#7ec8c0", "#8fbf90", "#d4a574"][i]
    cls = ["led", "led2", "led3"][i]
    r(x + 1, 18, 2, 2, col, cls)

r(24, 20, 6, 1, "#6a7a80")

# Centre: a timeline / frame sequence
r(30, 14, 38, 12, "#152026")
r(30, 14, 38, 1, "#7ea8b8")
for i, x in enumerate(range(32, 64, 6)):
    r(x, 17, 5, 6, "#0e161c")
    cls = ["led", "led2", "led3", "sweep"][i % 4]
    col = ["#7ec8c0", "#8fbf90", "#d4a574", "#7ea8b8"][i % 4]
    r(x + 1, 19, 3, 2, col, cls)

r(68, 20, 6, 1, "#6a7a80")

# Right: a playback board
r(74, 13, 20, 13, "#182028")
r(74, 13, 20, 1, "#d4a574")
r(78, 16, 12, 6, "#0e161c")
r(80, 18, 3, 2, "#7ec8c0", "glow")
r(85, 18, 3, 2, "#8fbf90", "glow2")
r(76, 23, 16, 1, "#4a5560")
r(78, 23, 6, 1, "#d4a574", "led3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; open models, licences vary"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-videogen.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
