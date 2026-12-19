"""Create the preprint from manuscript.md, checked CSV tables and vector geometry.
Run with python paper/build.py. All assets are local. See requirements.txt.
"""

import csv
import html
import re
import sys
from pathlib import Path
from itertools import product
from math import comb

from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE / "four-views"))
from verify_shadows import sources, network

for alias, file in [
    ("Book", "Lora_400Regular"),
    ("Sans", "Inter_400Regular"),
    ("Bold", "Inter_700Bold"),
]:
    fm.registerFont(TTFont(alias, str(HERE / "fonts" / (file + ".ttf"))))
W, H = A4
M = 48
B = W - 2 * M
navy = "#102B42"
ink = "#173549"
rust = "#AD3F26"
teal = "#006A69"
sky = "#ECF5F5"
grey = "#425F70"
light = "#B6CECF"
white = "#FFFFFF"
url = "https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/shadow-and-source"
source = (HERE / "manuscript.md").read_text(encoding="utf8")
pages = source.strip().split("\n---\n")
out = BASE / "The_Shadow_and_the_Source.pdf"
c = Canvas(str(out), pagesize=A4, invariant=1, pageCompression=1)
c.setTitle("The Shadow and the Source | Identifiability on finite lattices")
c.setSubject(
    "Binary projections, finite pixels, line sums, connectedness, simplex reconstruction and the six gold-edge sites"
)
c.setAuthor("Matthew Scott Gibson")


def text(x, y, s, face="Sans", sz=10, color=ink, anchor="left"):
    s = str(s)
    missing = [
        ch for ch in s if ord(ch) > 127 and ord(ch) not in fm.getFont(face).face.charWidths
    ]
    if missing:
        raise ValueError((face, missing, s))
    c.setFillColor(HexColor(color))
    c.setFont(face, sz)
    {"left": c.drawString, "right": c.drawRightString, "center": c.drawCentredString}[anchor](
        x, H - y, s
    )


def line(x, y, u, v, color=light, w=0.7):
    c.setLineWidth(w)
    c.setStrokeColor(HexColor(color))
    c.line(x, H - y, u, H - v)


def rect(x, y, w, h, color):
    c.setFillColor(HexColor(color))
    c.rect(x, H - y - h, w, h, fill=1, stroke=0)


def dot(x, y, r, color):
    c.setFillColor(HexColor(color))
    c.circle(x, H - y, r, fill=1, stroke=0)


def link(x, y, s, target, sz=9):
    text(x, y, s, "Sans", sz, teal)
    c.linkURL(
        target,
        (x, H - y - 3, x + fm.stringWidth(s, "Sans", sz), H - y + sz + 1),
        relative=0,
        thickness=0,
    )


def para(s, face="Book", sz=10.35, lead=14.4, after=7, color=ink, before=0):
    global y
    y += before
    missing = [
        ch for ch in s if ord(ch) > 127 and ord(ch) not in fm.getFont(face).face.charWidths
    ]
    display = html.escape(s, quote=False)
    for ch in set(missing):
        if ord(ch) not in fm.getFont("Sans").face.charWidths:
            raise ValueError(ch)
        display = display.replace(ch, '<font name="Sans">' + ch + "</font>")
    display = re.sub(r"\*\*(.*?)\*\*", r'<font name="Bold">\1</font>', display)
    style = ParagraphStyle(
        "p",
        fontName=face,
        fontSize=sz,
        leading=lead,
        textColor=HexColor(color),
        splitLongWords=0,
    )
    p = Paragraph(display, style)
    _, height = p.wrap(B, 900)
    p.drawOn(c, M, H - y - height)
    y += height + after


def table(data, heights=20, size=9.2, widths=None):
    global y
    widths = widths or [1 / len(data[0])] * len(data[0])
    for j, row in enumerate(data):
        x = M
        rect(M, y, B, heights, navy if j == 0 else sky if j % 2 else "#F8FAFB")
        for k, (cell, w) in enumerate(zip(row, widths, strict=True)):
            w *= B
            face = "Bold" if not j else "Sans"
            sz = min(size, (w - 9) / max(1, fm.stringWidth(cell, face, 1)))
            if sz < 7:
                raise ValueError((cell, sz))
            text(
                x + (6 if k == 0 else w - 6),
                y + (heights + sz * 0.72) * 0.5,
                cell,
                face,
                sz,
                white if not j else ink,
                "left" if k == 0 else "right",
            )
            x += w
        y += heights
    y += 7


def diagonal():
    global y
    pts = list(product(range(4), repeat=3))
    for i, title in enumerate(["37 occupied sites", "64 occupied sites"]):
        x = M + i * (B / 2 + 4)
        rect(x, y, B / 2 - 4, 162, navy)
        cx = x + B / 4 - 2
        text(cx, y + 19, title, "Bold", 10.6, white, "center")
        keys = {(a - c, b - c) for a, b, c in pts if i or min(a, b, c) == 0}
        for a, b in keys:
            dot(cx + 21 * (a - b / 2), y + 91 - 18.19 * b, 5.25, "#7CE1CD")
    y += 169


def center():
    global y
    rect(M, y, B, 91, sky)
    for k in range(4):
        text(M + 184 + 63 * k, y + 15, "Depth " + str(k), "Sans", 8.8, grey, "center")
    for j, mask in enumerate([11, 13]):
        Y = y + 37 + j * 32
        text(M + 12, Y + 3, "Source" if j == 0 else "Alternative", "Bold", 10, navy)
        text(M + 96, Y + 3, "Mask " + str(mask), "Sans", 9, grey)
        line(M + 184, Y, M + 373, Y, light, 1.6)
        for k in range(4):
            x = M + 184 + 63 * k
            dot(x, Y, 9, teal if mask >> k & 1 else rust)
            if not mask >> k & 1:
                dot(x, Y, 7, white)
            text(
                x,
                Y + 3,
                str(mask >> k & 1),
                "Bold",
                8.9,
                white if mask >> k & 1 else rust,
                "center",
            )
        text(W - M - 12, Y + 3, "3 sites", "Bold", 9.2, teal, "right")
    y += 98


def networks():
    global y
    for j, S in enumerate(sources()):
        edges, sizes, isolated = network(S)
        Y = y + j * 111
        rect(M, Y, B, 106, sky)
        text(M + 10, Y + 22, "Source " + "AB"[j], "Bold", 10, navy)
        text(M + 10, Y + 44, str(edges) + " links", "Sans", 9, grey)
        text(M + 10, Y + 62, " + ".join(map(str, sizes)), "Bold", 11, teal)
        text(M + 10, Y + 77, "Group sizes", "Sans", 8, grey)
        for k in range(4):
            x0 = M + 125 + 96 * k
            text(x0 + 28.5, Y + 15, "z = " + str(k), "Bold", 9, grey, "center")
            for a, b in product(range(4), repeat=2):
                x = x0 + 19 * a
                t = Y + 89 - b * 19
                p = (a, b, k)
                if p in S:
                    if (a + 1, b, k) in S:
                        line(x, t, x + 19, t, teal, 1.4)
                    if (a, b + 1, k) in S:
                        line(x, t, x, t - 19, teal, 1.4)
                dot(
                    x,
                    t,
                    4.4 if p in S else 1.6,
                    rust if p in isolated else teal if p in S else light,
                )
    y += 226


def pixels():
    global y
    with (BASE / "results/pixels.csv").open() as f:
        data = list(csv.DictReader(f))
    columns = ["0.409", "0.49", "0.5", "0.625"]
    for i, p in enumerate(columns):
        X = M + 12 + 125 * i
        text(X + 48, y + 10, "Pitch " + p, "Bold", 9.5, navy, "center")
        for rec in data:
            if rec["pitch"] != p:
                continue
            a, b, n = [
                int(rec[k])
                for k in ["phase_u_quarters", "phase_v_quarters", "singleton_sources"]
            ]
            x = X + 24 * a
            t = y + 18 + 18 * b
            color = teal if n == 5103 else "#D4E7E7" if n else "#F9E6DB"
            rect(x, t, 23, 17, color)
            text(
                x + 11.5,
                t + 11.4,
                n,
                "Bold",
                7.45,
                white if n == 5103 else navy if n else rust,
                "center",
            )
    y += 96


def dimension_table():
    with (BASE / "lab/examples/dimensions.csv").open() as f:
        data = [list(map(int, row)) for row in list(csv.reader(f))[1:]]
    rows = [["Side", "Dim.", "Sites", "Marks", "Hidden", "g1", "g2", "g3", "g4", "Bits"]]
    rows.extend([[f"{n:,}" for n in row] for row in data])
    table(rows, 16.7, 8.5, [0.065, 0.07, 0.133, 0.135, 0.106, 0.137, 0.108, 0.08, 0.055, 0.111])


def pixel_table():
    with (BASE / "results/pixels.csv").open() as f:
        rows = [r for r in csv.reader(f) if r[1:3] == ["0", "0"]]
    data = [["Pitch", "Pixels", "Images", "Unique", "Ambiguous", "Largest class"]]
    data += [[r[0]] + [f"{int(v):,}" for v in r[3:8]] for r in rows]
    table(data, 17, 8.9, [0.13, 0.13, 0.15, 0.16, 0.21, 0.22])


def edge_pair():
    with (BASE / "gold-edge/results/models.csv").open(encoding="utf8") as src:
        rows = [r for r in csv.DictReader(src) if r["c_only"] == "528" and r["both"] == "396"]
    if len(rows) != 2:
        raise ValueError("Expected two models for the ambiguity test")
    data = [["Vertices", "Sizes R", "Both", "Triangle", "Edge selected?"]]
    for row in rows:
        data.append(
            [
                row["vertices"],
                ", ".join(row["ranks"].split()),
                row["both"],
                row["triangle"],
                "Yes" if int(row["edge_selected"]) else "No",
            ]
        )
    table(data, 19, 9, [0.16, 0.29, 0.14, 0.17, 0.24])


def erasure():
    global y
    rect(M, y, B, 94, sky)
    for k, r in enumerate((3, 6, 11)):
        cx = M + (k + 0.5) * B / 3
        if k:
            line(cx - B / 6, y + 10, cx - B / 6, y + 84)
        text(cx, y + 18, f"Size {r}   ({comb(13,r):,})", "Bold", 10.3, navy, "center")
        dot(cx, y + 27, 3, navy)
        for step, label, color in [(-1, "Contained it", teal), (1, "Lacked it", rust)]:
            x = cx + step * 39
            size = r - int(step == -1)
            line(cx, y + 30, x, y + 49, color, 1.2)
            dot(x, y + 49, 2.6, color)
            text(x, y + 64, label, "Sans", 8.2, grey, "center")
            text(x, y + 79, f"{size}   ({comb(12,size):,})", "Bold", 10, color, "center")
    y += 101



SIX = BASE / "gold-edge" / "six-points" / "results"
gold = "#FFD26C"
aqua = "#79E1CE"
dim = "#BCD1DD"


def projection():
    """A true equilateral slice and an average of its projected coordinates."""
    global y
    rect(M, y, B, 157, navy)
    left, width = M+28, 138
    low = y + 134
    high = low - width * 3**0.5 / 2
    pos = lambda s: left + s * width / 36
    for i in (0, 36):
        line(pos(i), low, pos(18), high, dim, 1.1)
    line(left, low, left+width, low, gold, 1.3)
    for s in (9, 18, 27):
        u, v = pos(s), high if s == 18 else (high + low) / 2
        c.setDash(2, 2)
        line(u, v, u, low, aqua if s!=18 else dim)
        c.setDash()
        line(u, low-5, u+5, low-5, dim)
        line(u+5, low-5, u+5, low, dim)
        dot(u, v, 3.4, white if s == 18 else aqua)
    for i in range(37):
        dot(pos(i),low,2.8 if i%9 == 0 else .8,white if i in (0,18,36) else gold)
    for s, label in zip(range(0,37,9),('C · 0','9','18','27','D · 36')):
        text(pos(s),low+14,label,'Bold',9,white if s in (0,18,36) else gold,'center')
    text(pos(18)+10,high+4,"A","Bold",10,white)
    line(M+191,y+15,M+191,y+142,"#476174")
    x = M+210
    text(x,y+24,"PROJECTING AN EDGE MIDPOINT","Bold",9,aqua)
    text(x,y+48,"The vertex A projects to the center of CD.","Sans",10,white)
    text(x,y+69,"The midpoint of CA projects halfway from 0 to 18.","Sans",10,white)
    text(x,y+94,"(0 + 18) / 2 = 9","Bold",14,gold)
    text(x,y+117,"The midpoint of DA gives the reflected position.","Sans",10,white)
    text(x,y+140,"(36 + 18) / 2 = 27","Bold",14,gold)
    y += 164


def pair_positions():
    global y
    with (SIX / "layers.csv").open(encoding="utf8") as f:
        rows = {int(r["rank"]):r for r in csv.DictReader(f) if r["vertices"] == "13"}
    rect(M,y,B,127,navy)
    x=lambda i:M+21+(B-42)*i/36
    base=y+97
    points = {0,18,36}
    for idx,k in enumerate((2,3,6)):
        a,b=(int(rows[k][key]) for key in ("left","right"))
        points.update((a,b))
        v = y+16+idx*27
        line(x(a),v,x(a),base-7,dim)
        line(x(b),v,x(b),base-7,dim)
        for u,sign in ((x(a),-1),(x(b),1)):
            line(u,v,x(18)+sign*19,v,dim)
        text(x(18),v+3,"k = "+str(k),"Bold",9.2,aqua,"center")
    line(x(0),base,x(36),base,gold)
    for s in range(37):
        special=s in points
        color = white if s in (0,18,36) else gold if special else dim
        dot(x(s),base,4 if special else 1.7,color)
        if special:
            label = {0:'C · 0',36:'D · 36'}.get(s,str(s))
            text(x(s),base+18,label,'Bold',9.6,color,'center')
    y+=134


def masses():
    with (SIX / "edges.csv").open(encoding="utf8") as f:
        rows = [r for r in csv.DictReader(f) if r["C"]=="0" and r["D"]=="1"]
    table([["Simplex", "9", "12", "15", "18", "21", "24", "27", "Total"]] +
          [[str(int(r['vertices'])-1)+'D']+[f"{int(v):,}" for key,v in r.items()
           if key.startswith('site_') or key=='total'] for r in rows],
          18.5,9.3,[.15,.09,.09,.1,.13,.1,.09,.09,.16])


def control_pairs():
    global y
    with (SIX / "controls.csv").open(encoding="utf8") as f:
        coords = {r['rule']:set(map(int,r['off_center_interior'].split()))
                  for r in csv.DictReader(f) if r['intervals']=='36' and r['vertices']=='12'}
    rect(M,y,B,128,sky)
    xx=lambda i:M+145+(B-172)*(i-9)/18
    for i,(rule,title) in enumerate([("specified","Ranks 2, 3, 6"),("all","Ranks 2 through 11")]):
        base=y+24+i*61
        text(M+12,base+2,title,"Bold",10,navy)
        text(M+12,base+18,str(len(coords[rule]))+' off-center sites',"Sans",9,grey)
        line(xx(9)-9,base,xx(27)+9,base,grey)
        for s in range(9,28):
            active = s in coords[rule]
            new = active and s not in coords['specified']
            col=rust if new else teal if active else navy if s==18 else light
            if new:
                rect(xx(s)-4,base-4,8,8,col)
            else:
                dot(xx(s),base,4 if active or s==18 else 1.7,col)
            if active or s==18:
                text(xx(s),base+18,str(s),"Bold",8.7,col,"center")
    line(M+10,y+61,M+B-10,y+61,light)
    y+=135


def candidate_table():
    with (SIX / 'models.csv').open(encoding='utf8') as f:
        rows = [r for r in csv.DictReader(f) if int(r['matches_sites'])]
    out = [["Vertices","Face sizes","Endpoint hits","Off grid","At site 9"]]
    for r in rows:
        out.append([r['vertices'],r['ranks'].replace(' ', ', '),r['at_endpoints'],
                    r['off_grid'],r['count_at_9']])
    table(out,19.5,9.3,[.15,.34,.2,.15,.16])


def filters():
    global y
    import json
    data = json.loads((SIX/'summary.json').read_text())['models']
    step = B/4
    rect(M,y,B,82,navy)
    for j,(key,cap) in enumerate([('total','Total of 2,080'),('six_sites','Six sites'),
                                ('same_six','Same six sites'),('same_six_and_eleven_at_9','11 hits at site 9')]):
        cx = M+(j+.5)*step
        if j:
            line(cx-step/2,y+13,cx-step/2,y+69,'#496676')
        text(cx,y+39,data[key],"Bold",25,gold if j==3 else aqua,"center")
        text(cx,y+62,cap,"Sans",9.2,white,"center")
    y+=89


def content(block):
    global y
    if block.startswith("## "):
        para(block[3:], "Bold", 12.2, 15.6, 4, teal, 3)
    elif block.startswith("# "):
        para(block[2:], "Bold", 22, 26, 9, navy)
    elif block.startswith("|"):
        rows = [x.strip("|").split("|") for x in block.splitlines()]
        widths = list(map(float, rows[0]))
        table(rows[1:], widths=widths)
    elif block.startswith("> "):
        s = block[2:]
        sz = min(11.4, (B - 24) / fm.stringWidth(s, "Sans", 1))
        rect(M, y, B, 29, sky)
        rect(M, y, 3, 29, teal)
        text(W / 2, y + 18.5, s, "Sans", sz, navy, "center")
        y += 36
    elif block.startswith(":: "):
        para(block[3:], "Sans", 9, 12.3, 9, grey)
    elif block.startswith("FIG "):
        {
            "projection": projection,
            "pair_positions": pair_positions,
            "masses": masses,
            "control_pairs": control_pairs,
            "candidate_table": candidate_table,
            "filters": filters,
            "edge_pair": edge_pair,
            "erasure": erasure,
            "diagonal": diagonal,
            "center": center,
            "networks": networks,
            "pixels": pixels,
            "pixel_table": pixel_table,
            "dimension_table": dimension_table,
        }[block[4:]]()
    elif block.startswith("REF "):
        _, ref, target = block.split("|")
        para(ref, "Sans", 9.1, 12.4, 0, ink)
        link(M, y + 10, target, target, 8.6)
        y += 17
    elif block == "TITLE":
        text(M, y + 28, "The Shadow and the Source", "Bold", 31, navy)
        text(
            M,
            y + 53,
            "When can a finite lattice be recovered from its projections?",
            "Book",
            14,
            teal,
        )
        text(M, y + 79, "Matthew Scott Gibson", "Bold", 11, navy)
        text(
            M + 139,
            y + 79,
            "Crimson University   /   Crimson Symphony Media LLC",
            "Sans",
            9.1,
            grey,
        )
        link(M, y + 96, "ORCID 0009-0001-4167-201X", "https://orcid.org/0009-0001-4167-201X")
        link(M + 159, y + 96, "mattgibson.net", "https://www.mattgibson.net")
        link(M + 306, y + 96, "Paper, experiments and code", url)
        y += 111
    else:
        para(block)


bad = []
for page, body in enumerate(pages, 1):
    section, content_src = body.strip().split("\n", 1)
    c.bookmarkPage("p" + str(page))
    c.addOutlineEntry(section, "p" + str(page))
    text(M, 31, "THE LOGOS INVARIANT     /     CU-SHADOW-01", "Bold", 8.3, teal)
    text(
        W - M,
        31,
        "Research preprint    /    19 December 2026    /    v1.2",
        "Sans",
        8.3,
        grey,
        "right",
    )
    line(M, 40, W - M, 40)
    text(
        M, 815, "Matthew Scott Gibson      /      The Shadow and the Source", "Sans", 8.4, grey
    )
    text(W - M, 815, f"{page}    /    {len(pages)}", "Bold", 8.6, navy, "right")
    line(M, 800, W - M, 800)
    text(M, 64, section.upper(), "Bold", 9, teal)
    y = 76
    for block in re.split(r"\n\s*\n", content_src.strip()):
        content(block.strip())
    print(f"{page}   {y:.0f}   {section}")
    if y > 796:
        bad.append(page)
    c.showPage()
c.save()
if bad:
    raise SystemExit(f"Overflow on pages {bad}")
