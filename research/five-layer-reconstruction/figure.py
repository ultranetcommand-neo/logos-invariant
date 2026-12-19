"""Generate a deterministic, editable SVG diagram of the first profile."""
from pathlib import Path
import csv
from html import escape

root=Path(__file__).resolve().parent
data={r['order']:r for r in csv.DictReader((root/'data/first_profile.csv').open())}
ink='#f2f6f8'; muted='#adc0cc'; teal='#59e1ce'; gold='#ffca71'; base='#0b1f2d'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">',
     '<title id="title">Two orders pass the same three tests</title>',
     '<desc id="desc">Swapping the second and third nodes leaves the largest internal change, the closing change and the sum unchanged for H01.</desc>',
     '<rect width="1600" height="900" fill="'+base+'"/>']
def text(x,y,t,size,color=ink,weight=400,center=False,mono=False):
    font='DejaVu Sans Mono,monospace' if mono else 'Inter,Arial,sans-serif'
    anchor='middle' if center else 'start'
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-family="{font}" font-size="{size}" font-weight="{weight}">{escape(t)}</text>')
def line(x1,y1,x2,y2,c,w=2):
    svg.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>')
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="18"/>')
text(70,66,'THE LOGOS INVARIANT     /     FIVE-LAYER RECONSTRUCTION',24,teal,650)
text(70,154,'Two orders pass the same three tests',67,ink,700)
text(70,211,'Swap layers 2 and 3. Closure, the largest internal jump and the return stay the same.',32,muted)
for j,(order,title) in enumerate([('ABCDE','Atlas order'),('ACBDE','Alternative')]):
    r=data[order]
    y=354+j*195
    rect(64,y-101,1472,174,'#132f40')
    text(94,y-20,title,30,ink,650)
    text(94,y+27,'Sum = 0',25,teal,500,False,True)
    for i,ch in enumerate(order+'A'):
        x=365+i*219
        col=teal if ch in 'BC' else ink
        if i:
            c=gold if i in (4,5) else muted
            line(x-171,y,x-53,y,c,4)
            svg.append(f'<path d="M{x-66} {y-10}l18 10 -18 10Z" fill="{c}"/>')
            label=f"{float(r['step'+str(i)]):+.5f}".replace('-','−')
            text(x-109,y-24,label,24,c,600,True,True)
        svg.append(f'<circle cx="{x}" cy="{y}" r="38" fill="{base}" stroke="{col}" stroke-width="3"/>')
        text(x,y+12,str(ord(ch)-64),35,col,650,True)
text(72,701,'4 → 5    −0.130922',39,gold,650,False,True)
text(845,701,'5 → 1    +0.239011',39,gold,650,False,True)
text(72,749,'Largest internal change by magnitude',26,muted)
text(845,749,'Fixed return',26,muted)
line(70,794,1530,794,'#375568')
text(70,848,'Logvinovich & Perez  ·  Atlas v2.1.9  ·  H20, first human profile  ·  GSE113957',23,muted)
text(1210,848,'Values rounded',23,muted)
svg.append('</svg>')
(root/'two-orders.svg').write_text('\n'.join(svg)+'\n',encoding='utf8')
