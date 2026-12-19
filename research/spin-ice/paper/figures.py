"""Draw the vector figures from lattice coordinates and the listed witness.

All output files are deterministic. Requires the standard library only.
"""

from pathlib import Path
from itertools import combinations, product
from math import cos, sin, pi, sqrt
from html import escape
import csv

HERE = Path(__file__).resolve().parent
INK, GREEN, RUST = "#112f49", "#006d62", "#b74116"
GRAY, BG, FAINT = "#456173", "#f0f6f7", "#aac1cd"


class SVG:
    def __init__(self, name, h, bg=BG):
        self.path = HERE / (name + ".svg")
        self.s = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}">',
            f'<rect width="960" height="{h}" fill="{bg}"/>',
        ]

    def line(self, a, b, color=FAINT, width=3, dash=False):
        d = ' stroke-dasharray="7 7"' if dash else ""
        self.s.append(
            f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="{color}" stroke-linecap="round" stroke-width="{width}"{d}/>'
        )

    def dot(self, p, color=INK, r=10, shape="circle", stroke=BG):
        x, y = p
        args = f'fill="{color}" stroke="{stroke}" stroke-width="2.5"'
        if shape == "circle":
            self.s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" {args}/>')
        else:
            self.s.append(
                f'<path d="M{x:.3f} {y-r:.3f} l {r} {r} -{r} {r} -{r} -{r} Z" {args}/>'
            )

    def label(self, x, y, s, size=20, color=INK, anchor="middle", bold=False):
        self.s.append(
            f'<text x="{x}" y="{y}" font-size="{size}" font-family="Inter,Arial,sans-serif" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(str(s))}</text>'
        )

    def save(self):
        self.path.write_text("\n".join(self.s + ["</svg>"]) + "\n", encoding="utf8")


def rings():
    pic = SVG("rings", 225)
    for n in range(3):
        x = 160 + n * 320
        if n:
            pic.line((x - 160, 22), (x - 160, 203), "#cedfe3", 2)
        p = [(x + 80 * sin(pi * j / 3), 96 - 80 * cos(pi * j / 3)) for j in range(6)]
        for j in range(6):
            pic.line(
                p[j],
                p[(j + 1) % 6],
                GREEN if j < n else RUST if j == n else FAINT,
                7 if j <= n else 3,
                j == n,
            )
        for j, v in enumerate(p):
            pic.dot(
                v,
                INK if j == 0 else GREEN if j <= n else RUST if j == n + 1 else FAINT,
                14 if j == n + 1 else 10,
                "diamond" if j == n + 1 else "circle",
            )
        pic.label(
            x,
            210,
            ["D = 0     At the start", "D = 1     One hop", "D = 2     Two hops"][n],
            20,
            INK,
            bold=True,
        )
    pic.save()


def tree():
    pic = SVG("witness", 303)
    data = HERE.parent / "experiments/results/witness.csv"
    with data.open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 13
    coords = {"": (240, 162)}

    def step(p, k, sign):
        theta = 2 * pi / 3 * (int(k) - 1)
        return (p[0] + sign * 57 * sin(theta), p[1] - sign * 57 * cos(theta))

    for row in rows[1:]:
        path = row["slow_path"]
        prev = coords[path[:-1]]
        coords[path] = step(prev, path[-1], (-1) ** (len(path) - 1))
        pic.line(prev, coords[path], GREEN, 4)
    end = step(coords["12"], 3, 1)
    assert all(abs(a - b) < 1e-9 for a, b in zip(end, step(coords["32"], 1, 1)))
    pic.line(coords["32"], end, FAINT, 3, True)
    pic.line(coords["12"], end, RUST, 6, True)
    for i, j in [("", "1"), ("1", "12")]:
        pic.line(coords[i], coords[j], GREEN, 8)
    for row in rows:
        path = row["slow_path"].replace("-", "")
        pic.dot(coords[path], INK if not row["Q6_exits"] else GREEN, 11)
    pic.dot(end, RUST, 14, "diamond")
    for x, y, label in [
        (240, 197, "A000"),
        (268, 125, "B100"),
        (170, 62, "A130"),
        (116, 110, "B131"),
    ]:
        pic.label(x, y, label, 17, INK, "end" if x < 240 else "middle" if x == 240 else "start", True)
    pic.line((444, 24), (444, 279), "#c6d8df", 2)
    pic.label(484, 51, "A route through the 13-site tree", 23, INK, "start", True)
    for i, (lab, info) in enumerate(
        [
            ("Start", "A000  ·  minority 0"),
            ("Bond 1", "B100  ·  minority 0"),
            ("Bond 2", "A130  ·  minority 0"),
            ("Bond 3", "B131  ·  minority 1"),
        ]
    ):
        color = (INK, GREEN, GREEN, RUST)[i]
        pic.label(484, 105 + i * 49, lab, 20, color, "start", True)
        pic.label(629, 105 + i * 49, info, 20, color, "start")
    pic.save()


def blocked():
    pic = SVG("blocked", 219)
    for i in range(2):
        pic.line((320 + 320 * i, 18), (320 + 320 * i, 201), "#c6d8df", 2)
    path = [(52 + 54 * i, 97 + (-1) ** i * 17) for i in range(5)]
    for i in range(4):
        pic.line(path[i], path[i + 1], INK, 4)
    for p in path:
        pic.dot(p)
    for k, center in enumerate([480, 800]):
        for j in range(3):
            pt = (center + 70 * sin(2 * pi * j / 3), 105 - 70 * cos(2 * pi * j / 3))
            if k == 1 and j == 0:
                pic.line((center, 105), pt, FAINT, 3, True)
                pic.dot(pt, RUST, 14, "diamond")
            else:
                pic.line((center, 105), pt, INK, 4)
                pic.dot(pt)
        pic.dot((center, 105), INK, 12)
    for i, s in enumerate(["Path", "Three-leaf star", "One pinned neighbor"]):
        pic.label(160 + 320 * i, 196, s, 20, INK, bold=True)
    pic.save()


def pin():
    pic = SVG("pin", 201)
    nodes = {0: (480, 138)}
    for i in (-1, 1):
        for j in range(1, 5):
            nodes[i * j] = (480 + 96 * i * j, 138)
            pic.line(nodes[i * j], nodes[i * (j - 1)], INK, 4)
        nodes[5 * i] = (480 + 192 * i, 52)
        pic.line(nodes[5 * i], nodes[2 * i], INK, 4)
    for i, (x, y) in nodes.items():
        pic.dot((x, y), RUST if not i else INK, 13)
        pic.label(
            x,
            y + (38 if abs(i) != 5 else -18),
            ("213", "160", "161", "128", "117", "89")[abs(i)],
            20,
            RUST if i == 0 else INK,
            bold=True,
        )
    pic.label(480, 55, "106 × scaled mean", 19, GRAY)
    pic.save()


def shadow():
    pic = SVG("shadow", 360, "#102d46")
    v = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    states = list(product(range(2), repeat=4))
    edges = [
        (a, b) for a, b in combinations(states, 2) if sum(x != y for x, y in zip(a, b)) == 1
    ]
    pic.line((480, 20), (480, 340), "#4b647d", 2)
    for i in range(2):
        x = 240 + 480 * i
        pic.label(x, 39, ["16 spin states", "15 moment vectors"][i], 23, "#faffff", bold=True)
        p = {}
        z = {}
        for s in states:
            if i == 0:
                a, b, c = (2 * t - 1 for t in s[:3])
                h = 105 * (0.44 if s[3] else 1)
                X, Y, Z = (a + 0.28 * c) * h, (b + 0.21 * c) * h, c * h
            else:
                a, b, c = [sum(u * w for u, w in zip(s, z0)) for z0 in zip(*v)]
                r = 0.414
                t = 0.245
                X = 69 * (a * cos(r) - b * sin(r))
                f = 69 * (a * sin(r) + b * cos(r))
                Y = 69 * c * cos(t) - f * sin(t)
                Z = f * cos(t) + 69 * c * sin(t)
            p[s] = (x + X, 202 - Y)
            z[s] = Z
        for a, b in sorted(edges, key=lambda e: z[e[0]] + z[e[1]]):
            center = i == 1 and any(sum(k) in (0, 4) for k in (a, b))
            pic.line(
                p[a],
                p[b],
                "#c8b0fb" if center else "#cee1ef" if z[a] + z[b] > 0 else "#7093b1",
                2 if center else 3,
                center,
            )
        for s in states:
            q = abs(sum(s) - 2)
            pic.dot(
                p[s],
                ["#5be3cc", "#ffbf80", "#d6baff"][q],
                11 if q else 9,
                "diamond" if q == 1 else "circle",
                "#102d46",
            )
    pic.save()


if __name__ == "__main__":
    for draw in (rings, tree, blocked, pin, shadow):
        draw()
