"""Draw the gold edge and its control from Appendix C tables. No graphics library needed."""
import argparse
import csv
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
INK, DIM, PAPER, GOLD, TEAL, ORANGE = "#0b2336", "#afc8d5", "#f8fbfc", "#ffd065", "#77dfd3", "#ff9870"


def draw():
    with (HERE / "results/layers.csv").open(encoding="utf8") as f:
        rows = {int(r["rank"]): r for r in csv.DictReader(f) if r["vertices"] == "12"}
    with (HERE / "results/controls.csv").open(encoding="utf8") as f:
        sets = {r["rule"]: set(map(int, r["off_center_interior"].split()))
                for r in csv.DictReader(f) if r["vertices"] == "12" and r["intervals"] == "36"}
    points = sets["specified"]
    extra = sets["all"] - points
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">',
           '<title id="title">Six points on the gold edge</title>',
           '<desc id="desc">Among 37 sites, the centers of faces with 2, 3 or 6 vertices project to 9, 12, 15, 21, 24, 27 and the midpoint 18. Adding size 9 also hits 16 and 20.</desc>',
           f'<rect width="1600" height="900" fill="{INK}"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, value, size=28, color=PAPER, weight=400, anchor="middle"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>')

    def line(x, y, x2, y2, color, width=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>')

    def dot(x, y, r, color):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    text(80, 64, "THE LOGOS INVARIANT     /     APPENDIX C", 22, TEAL, 700, "start")
    text(1520, 64, "MATTHEW SCOTT GIBSON    ·    CRIMSON UNIVERSITY", 20, DIM, 400, "end")
    text(78, 148, "Six points on the gold edge", 68, PAPER, 700, "start")
    text(80, 200, "Project the centers of faces with 2, 3 or 6 vertices onto a marked edge of a regular simplex.", 31, DIM, 400, "start")
    for j, k in enumerate((2, 3, 6)):
        a, b = (80 + 40 * int(rows[k][side]) for side in ("left", "right"))
        y = 270 + j * 66
        for x, sign in ((a, -1), (b, 1)):
            line(x, 449, x, y, TEAL)
            line(x, y, 800 + sign * 96, y, TEAL)
        text(800, y+9, f"{k} vertices", 27, TEAL, 700)
    line(80, 469, 1520, 469, GOLD, 3)
    for i in range(37):
        x = 80 + i * 40
        main = i in points or i in (0, 18, 36)
        color = GOLD if i in points else PAPER if main else DIM
        dot(x, 469, 13 if main else 5, color)
        if main:
            text(x, 522, {0:"C · 0", 36:"D · 36"}.get(i, i), 29, color, 700)
    text(800, 581, "The midpoint at 18 receives faces containing both endpoints or neither.", 27, DIM)
    line(80, 626, 1520, 626, "#385569")
    text(80, 687, "What if we include nine-vertex faces?", 33, PAPER, 700, "start")
    text(80, 739, "Size 9 adds two sites, 16 and 20.", 29, ORANGE, 700, "start")
    text(80, 784, "The other three pairs stay in place.", 27, DIM, 400, "start")
    line(820, 729, 1504, 729, DIM)
    for i in range(9, 28):
        x = 820 + (i-9) * 38
        if i in extra:
            out.append(f'<rect x="{x-10}" y="719" width="20" height="20" fill="{ORANGE}"/>')
        else:
            dot(x, 729, 10 if i in points or i == 18 else 4, GOLD if i in points else PAPER if i == 18 else DIM)
        if i in points | extra or i == 18:
            text(x, 777, i, 24, ORANGE if i in extra else PAPER if i == 18 else GOLD, 700)
    text(80, 855, "37 SITES    /    36 INTERVALS    /    POSITIONS COUNTED FROM ZERO", 20, TEAL, 700, "start")
    text(1520, 855, "github.com/ultranetcommand-neo/logos-invariant", 22, DIM, 400, "end")
    return "\n".join(out + ["</g>", "</svg>", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    path = HERE / "Six_Points.svg"
    if parser.parse_args().write:
        path.write_bytes(draw().encode("utf8"))
    if path.read_text(encoding="utf8") != draw():
        raise ValueError("Six_Points.svg differs from its data")
    print("PASS Illustration matches the projection and control tables")
