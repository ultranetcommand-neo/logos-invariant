"""Regenerate Bars_Reading_Guide.pdf offline with Python 3.11+.

Install the shared dependency with
python -m pip install -r ../shadow-and-source/paper/requirements.txt
from this directory, then run python build_guide.py from here.
"""

import csv
import os
import re
from itertools import combinations
from math import comb, cos, pi, sin
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "shadow-and-source" / "paper" / "fonts"
REPO = "https://github.com/ultranetcommand-neo/logos-invariant"
STUDY = REPO + "/tree/main/research/shadow-and-source"
PAPER = REPO + "/blob/main/research/shadow-and-source/The_Shadow_and_the_Source.pdf#page=13"
RANKS = (2, 3, 6)
INK, TEAL, TEXT, MUTED = "#0F253C", "#006862", "#213F55", "#425E71"
RULE, GREEN, GOLD, AQUA = "#B8CBCF", "#DFF4F0", "#FFD07A", "#82DFD4"
_, HEIGHT = letter

# One annotation per preprint in Sources.csv, in reading order.
NOTES = (
    "Read Eq. (10) for the 13D tensors, then §3 for the two extra labels. Section 6 presents a toy model.",
    "Figure 1 illustrates different descriptions of a single system. Section 8 explains the 13D proposal.",
    "An earlier account of the 78, 286 and 1,716 components and the question of one effective time.",
    "The algebraic motivation for organizing different supersymmetry descriptions in 13 dimensions.",
    "A short route into the two ways of projecting a 64-component spinor down to 32 components.",
    "An alternative 11+3 construction illustrates why the total of 2,080 alone cannot select 13D.",
    "The authors impose constraints on position and momentum, then examine different gauge choices.",
    "The shadow analogy leads into transformations between field theories in different spacetimes.",
    "Compare five choices of gauge. Section VI identifies the quantities that agree across the five shadows.",
    "A later application of 4+2 to 3+1 reduction. The appendix explains the phase-space construction.",
)


def text(x, y, s, font="R", size=11, color=INK, side="left"):
    missing = {ch for ch in s if ord(ch) not in fm.getFont(font).face.charWidths}
    if missing:
        raise ValueError(f"Missing glyphs in {font}: {missing}")
    c.setFillColor(HexColor(color))
    c.setFont(font, size)
    draw = {"left": c.drawString, "right": c.drawRightString, "center": c.drawCentredString}
    draw[side](x, HEIGHT - y, s)


def para(x, y, s, width=522, font="R", size=11, color=TEXT, lead=15.1):
    for row in simpleSplit(s, font, size, width):
        text(x, y, row, font, size, color)
        y += lead
    return y


def box(x, y, w, h, color):
    c.setFillColor(HexColor(color))
    c.rect(x, HEIGHT - y - h, w, h, fill=1, stroke=0)


def line(x, y, u, v, color=RULE, width=0.6):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    c.line(x, HEIGHT - y, u, HEIGHT - v)


def dot(x, y, r, color):
    c.setFillColor(HexColor(color))
    c.circle(x, HEIGHT - y, r, fill=1, stroke=0)


def link(x, y, w, h, url):
    c.linkURL(url, (x, HEIGHT - y - h, x + w, HEIGHT - y), thickness=0)


def top(n, title):
    tag = f"p{n}"
    c.bookmarkPage(tag)
    c.addOutlineEntry(title, tag)
    text(43, 37, "THE LOGOS INVARIANT     /     RESEARCH NOTES", "B", 9, TEAL)
    text(569, 37, f"ITZHAK BARS     /     {n:02d}", "R", 9, MUTED, "right")
    line(43, 49, 569, 49)
    line(43, 747, 569, 747)
    text(43, 765, "The simplex comparison is an analysis for this guide, separate from the cited papers.",
         "R", 8.8, MUTED)
    text(569, 765, "19 DEC 2026", "R", 8.5, MUTED, "right")


def introduction(source):
    title = "Thirteen dimensions and the simplex"
    top(1, title)
    text(42, 94, title, "L", 27.2)
    para(44, 123, "Start with paper 01, pages 4–5. Bars, Deliduman and Minic explore a formulation "
         "of 11D M-theory with one extra space coordinate and one extra time coordinate. Gauge "
         "symmetry lets a system have multiple descriptions. Their 13D model is theoretical.",
         size=11.3, lead=16.3)
    link(44, 108, 160, 19, source + "#page=4")
    box(43, 181, 526, 147, INK)
    points = [(487 + 60 * cos(2*pi*i/13), 255 + 60 * sin(2*pi*i/13)) for i in range(13)]
    for a, b in combinations(points, 2):
        line(*a, *b, "#487985", 0.37)
    line(*points[0], *points[6], GOLD, 1.7)
    for i, point in enumerate(points):
        dot(*point, 3.1, GOLD if i in (0, 6) else "#7EF1DB")
    text(60, 207, "PAPER 01    /    EQUATION (10)    /    PAGE 4", "B", 9.2, AQUA)
    link(60, 193, 250, 20, source + "#page=4")
    text(60, 249, "78 + 286 + 1,716 = 2,080", "R", 22.5, "#FFFFFF")
    para(60, 279, "The authors count independent components of antisymmetric tensors. A 12-simplex "
         "has 13 vertices. Choosing the same subsets of labels counts its faces.",
         344, "R", 10.7, "#ECF6FA", 14.3)
    text(43, 364, "What the counts have in common", "L", 18)
    columns = [44, 171, 290, 470]
    for x, name in zip(columns, ["13D TENSOR", "LABEL CHOICES", "12-SIMPLEX", "COUNT"]):
        text(x, 392, name, "B", 8.9, TEAL)
    line(43, 401, 569, 401)
    for i, (k, face) in enumerate(zip(RANKS, ["Edges", "Triangles", "5-dimensional faces"])):
        y = 420 + 24*i
        row = [f"{k}-form", f"13 choose {k}", face, f"{comb(13, k):,}"]
        for x, s in zip(columns, row):
            text(x, y, s, "R", 10.8)
        line(43, y + 6, 569, y + 6)
    text(43, 506, "Marking the edge CD", "L", 18)
    para(44, 530, "In section 3 the authors separate two light-cone indices from the other eleven. "
         "Label those two C and D for comparison. Among the 2,080 subsets, 528 include C alone, "
         "528 include D alone, and 1,024 include both or neither. Every pair of labels gives this split.",
         lead=15)
    text(44, 592, "528 = 11 + 55 + 462", "B", 12.6, TEAL)
    text(220, 592, "C only, for subsets of size 2, 3 and 6 respectively.", "R", 10.5, MUTED)
    box(43, 615, 526, 112, GREEN)
    text(57, 637, "WHERE THE COMPARISON ENDS", "B", 9.1, TEAL)
    para(57, 659, "The shared counting rule uses 13 labels. Bars’s metric has 11 space and two time "
         "directions. Our Euclidean 12-simplex supplies neither that metric nor the gauge constraints. "
         "The earlier 37-point test used an 11-simplex with 12 vertices. Page 3 proposes a geometric "
         "rule for keeping six sites. Bars’s equations do not prescribe removing the other 31.",
         493, "R", 10.5, TEXT, 14.7)
    c.linkRect("", "p3", (56, HEIGHT - 720, 556, HEIGHT - 647), thickness=0)
    c.showPage()


def reading_route(records):
    top(2, "Reading order and source links")
    text(42, 91, "A reading route through ten papers", "L", 26)
    text(44, 115, "Select a title to open its arXiv PDF. Page numbers follow the PDFs in the archive.",
         "R", 10.5, MUTED)
    y = 141
    for i, (record, note) in enumerate(zip(records, NOTES, strict=True), 1):
        line(43, y - 13, 569, y - 13)
        text(44, y + 1, f"{i:02d}", "B", 11.5, TEAL)
        end = para(75, y, record["title"], 492, "B", 10.5, TEAL, 12)
        pages = record["suggested_pages"]
        first = re.search(r"\d+", pages).group()
        link(75, y - 10, 493, end - y + 1, record["PDF"] + "#page=" + first)
        text(75, end + 2, re.sub(r", (?=\d{4})", "   /   ", record["byline"], count=1),
             "R", 9, MUTED)
        text(568, end + 2, pages, "R", 8.9, MUTED, "right")
        end = para(75, end + 16, note, 493, "R", 9.45, TEXT, 12)
        y = end + 15
    if y > 719:
        raise ValueError(f"Reading list too long ({y})")
    text(44, 724, "Itzhak Bars at USC    /    Research overview and lectures", "B", 10, TEAL)
    link(44, 707, 400, 23, "https://dornsife.usc.edu/bars/research/")
    c.showPage()


def counts(n):
    """Multiplicity per site for one edge, including all faces of each chosen size."""
    sites = {18: 0}
    for k in RANKS:
        displacement, remainder = divmod(18, k)
        if remainder:
            raise ValueError("The selected rank misses the integer grid")
        sites[18 - displacement] = sites[18 + displacement] = comb(n - 2, k - 1)
        sites[18] += comb(n - 2, k) + comb(n - 2, k - 2)
    return sites


def edge_diagram():
    """Draw the 37 samples at equal spacing, with nested arcs pairing equal ranks."""
    def x(site):
        return 306 + 13 * (site - 18)

    box(43, 187, 526, 160, INK)
    text(60, 208, "C ONLY", "B", 8.9, AQUA)
    text(552, 208, "D ONLY", "B", 8.9, AQUA, "right")
    for k, top_y in zip(RANKS, [207, 232, 257]):
        left, right = x(18 - 18 // k), x(18 + 18 // k)
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.9)
        c.bezier(left, HEIGHT-285, left, HEIGHT-top_y, 272, HEIGHT-top_y, 306, HEIGHT-top_y)
        c.bezier(right, HEIGHT-285, right, HEIGHT-top_y, 340, HEIGHT-top_y, 306, HEIGHT-top_y)
        box(288, top_y - 7, 36, 14, INK)
        text(306, top_y + 3, f"k = {k}", "B", 9.7, GOLD, "center")
    line(x(0), 285, x(36), 285, "#8CA9B6", 1)
    for site in range(37):
        dot(x(site), 285, 1.9, "#8CA9B6")
    for site in sorted(counts(13)):
        color = GOLD if site != 18 else AQUA
        dot(x(site), 285, 4.4, color)
        text(x(site), 305, str(site), "B", 10.4, color, "center")
    for site, label in [(0, "C = 0"), (36, "D = 36")]:
        text(x(site), 305, label, "R", 9.4, "#ECF6FA", "center")
    text(306, 331, "Six gold sites lie off center. Faces with both or neither endpoint land at 18.",
         "R", 10.2, "#ECF6FA", "center")


def projection(source):
    title = "Six sites on a 37-point edge"
    top(3, title)
    text(42, 91, title, "L", 26)
    para(44, 119, "Take a regular Euclidean simplex with 12 or 13 vertices. Mark 37 equally spaced "
         "sites on CD, from 0 to 36. Every other vertex is equally far from C and D, so its "
         "perpendicular projection falls at 18. To project the centroid of a face with k vertices, "
         "average their projected positions. We keep each distinct off-center site hit exactly.", size=11.1, lead=15.6)
    edge_diagram()
    para(44, 371, "With C alone, the average is 18 − 18/k. With D alone, it is 18 + 18/k. "
         "For example, a triangle with C and two other vertices away from CD gives "
         "(0 + 18 + 18) / 3 = 12. Its partner with D gives 24.", size=10.7, lead=14.6)
    text(43, 425, "How many faces land at each site?", "L", 17.5)
    sites = sorted(counts(13))
    box(43, 438, 526, 22, GREEN)
    text(51, 453, "SITE ON CD", "B", 9, TEAL)
    for i, site in enumerate(sites):
        text(180 + i*60, 453, str(site), "B", 10, TEAL, "center")
    for n, y in [(13, 476), (12, 499)]:
        text(51, y, f"{n} vertices", "B", 10.5)
        values = counts(n)
        for i, site in enumerate(sites):
            text(180 + i*60, y, f"{values[site]:,}", "R", 10.5, INK, "center")
        line(43, y + 7, 569, y + 7)
    para(44, 525, "Each row counts all faces with 2, 3 or 6 vertices for a single edge. Every one of the 78 edges "
         "on 13 vertices gives the first row. All 66 edges on 12 vertices give the second.",
         size=10.4, lead=14)
    text(43, 573, "Which choices matter?", "L", 17.5)
    para(44, 595, "Equation (10) supplies the ranks in 13D. We choose to use them in both simplices. An exact "
         "off-center hit requires k to divide 18. If we limit k to 2 through half the vertex count, "
         "rounded down, only 2, 3 and 6 work. Among all proper faces with k ≥ 2, rank 9 adds sites 16 and 20.", size=10.5, lead=14.1)
    link(44, 584, 80, 14, source + "#page=4")
    box(43, 641, 526, 66, GREEN)
    text(56, 661, "10 × 666 + 6 = 6,666", "B", 12.4, TEAL)
    text(556, 661, "RETROSPECTIVE COUNT   /   11-SIMPLEX", "B", 8.7, TEAL, "right")
    para(56, 680, "Ten triangular patches share CD. Each has 1 + 2 + … + 36 = 666 sites off CD. We count "
         "the six gold sites once. We knew the target in advance. The physics does not require this filter.", 499, "R", 10.1, TEXT, 13.5)
    text(44, 730, "The Shadow and the Source v1.2, Appendix C", "B", 9.6, TEAL)
    link(44, 717, 235, 17, PAPER)
    text(568, 730, "Six-point test on GitHub", "B", 9.6, TEAL, "right")
    link(436, 717, 133, 17, STUDY + "/gold-edge/six-points")
    c.showPage()


if __name__ == "__main__":
    for alias, name in [("B", "Inter_700Bold"), ("R", "Inter_400Regular"), ("L", "Lora_400Regular")]:
        fm.registerFont(TTFont(alias, str(FONTS / (name + ".ttf"))))
    with (HERE / "Sources.csv").open(encoding="utf-8", newline="") as stream:
        records = list(csv.DictReader(stream))
    os.environ["SOURCE_DATE_EPOCH"] = "1797638400"  # 19 December 2026, 00:00 UTC
    c = Canvas(str(HERE / "Bars_Reading_Guide.pdf"), pagesize=letter, invariant=1, pageCompression=1)
    c.setTitle("Itzhak Bars | Thirteen dimensions and the simplex")
    introduction(records[0]["PDF"])
    reading_route(records)
    projection(records[0]["PDF"])
    c.save()
