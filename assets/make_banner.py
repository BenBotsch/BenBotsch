"""Write banner-linkedin.svg and banner-github.svg (1584x396).

Run with: uv run --with numpy make_banner.py
The LinkedIn profile photo covers the lower left (x < 440, y > 200), so that variant keeps its
text right of it. GitHub covers nothing and gets centred, larger text.
The README embeds banner-github.png, a 1584x396 browser screenshot of the SVG, so that the fonts
do not depend on the viewer.
"""

from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np

W, H = 1584, 396
HEADLINE, HIGHLIGHT = "I TEACH MACHINES TO ", "SEE."
ROLE = "Machine Learning Engineer  ·  Computer Vision & MLOps"
BOOKS = "Author of two textbooks  ·  Springer Spektrum  ·  De Gruyter"
# (x in -1..1, depth in 0..1, height, label)
PEAKS = [
    (-0.02, 0.45, 82, None),
    (0.40, 0.30, 108, "scratches"),
    (0.78, 0.55, 86, None),
]
LASER_X = 0.20
CYAN, VIOLET, PINK = np.array([40, 220, 255]), np.array([150, 90, 255]), np.array([255, 70, 190])
ACCENT = "#28dcff"

xs, zs = np.linspace(-1, 1, 130), np.linspace(0, 1, 48)
X, Z = np.meshgrid(xs, zs)
Y = 7 * np.sin(5 * X + 3 * Z) * np.cos(9 * Z - 2 * X) + 4 * np.sin(17 * X) * np.sin(13 * Z)
for px, pz, height, _ in PEAKS:
    Y += height * np.exp(-(((X - px) / 0.08) ** 2 + ((Z - pz) / 0.13) ** 2))

depth = 1 + 1.5 * Z
SX, SY = W / 2 + X * 1350 / depth, 196 + 180 / depth - Y / depth


def color(x: float, height: float, fade: float) -> str:
    t = (x + 1) / 2
    k = min(max((height - 20) / 80, 0), 1)
    mixed = (CYAN * (1 - t) + VIOLET * t) * (1 - k) + PINK * k
    return "#{:02x}{:02x}{:02x}".format(*(int(v) for v in mixed * fade))


def path(points) -> str:
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)


mesh: list[str] = []
for j in range(len(zs) - 1, -1, -1):
    fade = 1 - 0.75 * zs[j]
    for i in range(0, len(xs) - 1, 4):
        end = min(i + 5, len(xs))
        mid = min(i + 2, len(xs) - 1)
        mesh.append(
            f'<path d="{path(zip(SX[j, i:end], SY[j, i:end]))}" '
            f'stroke="{color(X[j, mid], Y[j, mid], fade)}"/>'
        )
    if j < len(zs) - 1:
        for i in range(0, len(xs) - 1, 2):
            mesh.append(
                f'<path d="{path([(SX[j, i], SY[j, i]), (SX[j + 1, i], SY[j + 1, i])])}" '
                f'stroke="{color(X[j, i], Y[j, i], fade / 3)}"/>'
            )
    for i in range(0, len(xs), 3):
        if Y[j, i] > 35:
            mesh.append(
                f'<circle cx="{SX[j, i]:.1f}" cy="{SY[j, i]:.1f}" r="{2.4 * fade:.1f}" '
                'fill="#ffc8f0"/>'
            )

li = int(np.argmin(abs(xs - LASER_X)))
scan = list(zip(SX[:, li], SY[:, li]))
laser = [f'<path d="{path(scan)}" stroke="#78ffdc" stroke-width="3"/>']
laser += [f'<path d="M{x:.1f} {y:.1f} v-70" stroke="#147060"/>' for x, y in scan[::3]]

boxes: list[str] = []
for px, pz, height, label in PEAKS:
    if label is None:
        continue
    i, j = int(np.argmin(abs(xs - px))), int(np.argmin(abs(zs - pz)))
    cx, top = SX[j, i], SY[j - 3 : j + 4, i - 4 : i + 5].min()
    left, up, right = cx - 76, top - 10, cx + 76
    low = top + height / (1 + 1.5 * pz) + 14
    for x, y, dx, dy in [(left, up, 1, 1), (right, up, -1, 1), (left, low, 1, -1), (right, low, -1, -1)]:
        boxes.append(
            f'<path d="M{x + 22 * dx:.1f} {y:.1f} H{x:.1f} V{y + 16 * dy:.1f}" '
            f'stroke="{ACCENT}" stroke-width="3"/>'
        )
    boxes.append(
        f'<rect x="{left:.1f}" y="{up - 28:.1f}" width="{len(label) * 11 + 14:.1f}" height="26" '
        f'fill="{ACCENT}"/><text x="{left + 7:.1f}" y="{up - 9:.1f}" font-family="Consolas, monospace" '
        f'font-weight="bold" font-size="20" fill="#080e14">{escape(label)}</text>'
    )

glows = "".join(
    f'<radialGradient id="g{n}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r * 1.6}">'
    f'<stop offset="0" stop-color="{c}"/><stop offset=".3" stop-color="{c}" stop-opacity=".7"/>'
    f'<stop offset=".62" stop-color="{c}" stop-opacity=".18"/>'
    f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    for n, (cx, cy, r, c) in enumerate(
        [(1330, 140, 420, "#0d0214"), (760, 420, 480, "#000a13"), (180, 60, 300, "#02030b")]
    )
)
back = "".join(
    f'<rect width="{W}" height="{H}" fill="url(#g{n})" style="mix-blend-mode:screen"/>'
    for n in range(3)
)


def glow_filter(name: str, radii: list[int]) -> str:
    blurs = "".join(
        f'<feGaussianBlur in="SourceGraphic" stdDeviation="{r}" result="b{r}"/>' for r in radii
    )
    nodes = "".join(f'<feMergeNode in="b{r}"/>' for r in reversed(radii))
    return (
        f'<filter id="{name}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}" '
        f'color-interpolation-filters="sRGB">{blurs}<feMerge>{nodes}'
        '<feMergeNode in="SourceGraphic"/></feMerge></filter>'
    )


def build(x: int, anchor: str, role_size: int, books_size: int) -> str:
    font = "font-family=\"Bahnschrift, 'DIN Alternate', sans-serif\""
    place = f'x="{x}" text-anchor="{anchor}" {font} xml:space="preserve"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{glows}{glow_filter("mesh", [2])}{glow_filter("laser", [4, 14])}{glow_filter("hud", [5])}
</defs>
<g style="isolation:isolate"><rect width="{W}" height="{H}" fill="#000002"/>{back}</g>
<g id="mesh" fill="none" stroke-width="1" filter="url(#mesh)" style="mix-blend-mode:screen">{"".join(mesh)}</g>
<g id="laser" fill="none" stroke-width="1" filter="url(#laser)">{"".join(laser)}</g>
<g id="detections" fill="none" filter="url(#hud)">{"".join(boxes)}</g>
<g id="headline">
<text {place} y="104" font-weight="bold" font-size="70"><tspan fill="#ffffff">{escape(HEADLINE)}</tspan><tspan fill="{ACCENT}">{escape(HIGHLIGHT)}</tspan></text>
<text {place} y="154" font-size="{role_size}" fill="#eef3ff">{escape(ROLE)}</text>
<text {place} y="191" font-size="{books_size}" fill="#9fb0cc">{escape(BOOKS)}</text>
</g>
</svg>
"""


for name, args in {"linkedin": (470, "start", 31, 23), "github": (W // 2, "middle", 36, 28)}.items():
    target = Path(__file__).with_name(f"banner-{name}.svg")
    target.write_text(build(*args), encoding="utf-8", newline="\n")
