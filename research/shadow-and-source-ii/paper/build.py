"""Typeset the seven-page manuscript. Run python paper/build.py after pip install -r paper/requirements.txt."""
from pathlib import Path
import re, csv, html
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
for key,f in [('S','Inter_400Regular'),('B','Inter_700Bold'),('R','Lora_400Regular'),('G','DejaVuSans')]:
    p=HERE/'fonts'/(f+'.ttf')
    if not p.exists():p=ROOT.parent/'shadow-and-source'/'paper'/'fonts'/p.name
    fm.registerFont(TTFont(key,str(p)))
W,H=A4
M=46
L=W-2*M
INK='#193449'
DARK='#102B42'
SEA='#006662'
SOFT='#E9F5F4'
MUTE='#455D70'
FADE='#B7CFD0'
RUST='#9A4126'
WARM='#FFF1E6'
WHITE='#FFFFFF'
url='https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/shadow-and-source-ii'
pages=(HERE/'manuscript.md').read_text(encoding='utf8').strip().split('\n---\n')
c=Canvas(str(ROOT/'The_Shadow_and_the_Source_II.pdf'),pagesize=A4,invariant=1,pageCompression=1)
c.setTitle('The Shadow and the Source II | Relational Reconstruction, Numerical Invariance and Lexical Correspondence in the Greek New Testament')
c.setSubject('An exploratory corpus study of numerical collisions and verb lemmas')
c.setAuthor('Matthew Scott Gibson')
def rect(x,t,w,h,color):
    c.setFillColor(HexColor(color))
    c.rect(x,H-t-h,w,h,fill=1,stroke=0)
def line(x,t,u,b,color=FADE,width=.7):
    c.setLineWidth(width)
    c.setStrokeColor(HexColor(color))
    c.line(x,H-t,u,H-b)
def txt(x,t,s,sz=10,font='S',color=INK,align='left'):
    if re.search('[\u0370-\u03ff\u1f00-\u1fff]',s):font='G'
    for ch in s:
        if ord(ch)>127 and ord(ch) not in fm.getFont(font).face.charWidths:
            raise ValueError((ch,font))
    c.setFont(font,sz)
    c.setFillColor(HexColor(color))
    {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,H-t,s)
def para(s,font='R',sz=10.65,lead=15.25,after=9,color=INK,before=0):
    global y
    y+=before
    s=html.escape(s,quote=False)
    s=re.sub(r'([\u0370-\u03ff\u1f00-\u1fff]+)',r'<font name="G">\1</font>',s)
    for ch in set(s):
        if ord(ch)>127 and ord(ch) not in fm.getFont(font).face.charWidths and not re.match('[\u0370-\u03ff\u1f00-\u1fff]',ch):
            if ord(ch) not in fm.getFont('G').face.charWidths:raise ValueError(ch)
            s=s.replace(ch,'<font name="G">'+ch+'</font>')
    s=re.sub(r'\*\*(.*?)\*\*',r'<font name="B">\1</font>',s)
    s=re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<link color="#006662" href="\2"><u>\1</u></link>',s)
    p=Paragraph(s,ParagraphStyle('copy',fontName=font,fontSize=sz,leading=lead,textColor=HexColor(color),splitLongWords=0))
    _,h=p.wrap(L,1000)
    p.drawOn(c,M,H-y-h)
    y+=h+after
def table(rows,ws,ht=21,left=(0,),highlight=None):
    global y
    for i,row in enumerate(rows):
        x=M
        rect(x,y,L,ht,DARK if not i else '#D9EEEB' if i==highlight else '#EDF4F5' if i%2 else '#F7F9F9')
        for j,(val,w) in enumerate(zip(row,ws,strict=True)):
            w*=L
            font='G' if re.search('[\u0370-\u03ff\u1f00-\u1fff]',val) else 'B' if not i or i==highlight else 'S'
            fs=min(9.25,(w-11)/fm.stringWidth(val,font,1)) if val else 9
            if fs<7.4:raise ValueError((val,fs))
            txt(x+6 if j in left else x+w-6,y+ht*.5+fs*.36,val,fs,font,WHITE if not i else SEA if i==highlight else INK,'left' if j in left else 'right')
            x+=w
        y+=ht
    y+=10
def split():
    global y
    rect(M,y,L,154,'#F3F7F8')
    txt(W/2,y+19,'SAME TWO SCORES      6,328  /  6,318',10,'B',DARK,'center')
    txt(W/2,y+37,'Does an earlier verse in the chapter open with 2,701 under both rules?',10,'S',MUTE,'center')
    for side,label,answer,detail,color in [(-1,'Matthew 27:34','NO','No qualifying opening',RUST),(1,'1 Peter 2:22','YES','1 Peter 2:3, words 1–4',SEA)]:
        a=W/2+side*L*.238
        line(W/2,y+47,a,y+66,color,1.35)
        c.setFillColor(HexColor(color));c.circle(a,H-y-66,3.3,stroke=0,fill=1)
        txt(a,y+87,label,12,'B',DARK,'center')
        txt(a,y+105,answer,10,'B',color,'center')
        txt(a,y+122,detail,10,'S',MUTE,'center')
    txt(W/2,y+143,'The shared verb links Matthew to the opening in 1 Peter 2:3.',9.3,'B',SEA,'center')
    y+=166
def prefix():
    global y
    widths=[51,113,59,100,60,L-383]
    x=M
    for j,(word,score,w) in enumerate(zip(['εἰ','ἐγεύσασθε','ὅτι','χρηστὸς','ὁ','κύριος'],['15','828','380','1,478','70','800'],widths)):
        color=SEA if j<4 else RUST
        rect(x,y,w-1.3,53,SOFT if j<4 else WARM)
        txt(x+w/2,y+20,word,11,'G',DARK,'center')
        txt(x+w/2,y+40,score,11,'B',color,'center')
        x+=w
    for start,width,msg,col in [(M,323,'Opening   /   2,701',SEA),(M+323,L-323,'Remainder   /   870',RUST)]:
        line(start,y+56,start+width-1.3,y+56,col,1.7)
        txt(start+width/2,y+73,msg,10,'B',col,'center')
    y+=90
def body(block):
    global y
    if block.startswith('# '):
        para(block[2:],'B',30 if page==1 else 21.5,36 if page==1 else 26,5 if page==1 else 12,DARK)
    elif block.startswith('## Relational'):
        para(block[3:],'R',15.7,20.7,11,SEA)
    elif block.startswith('Matthew Scott'):
        para(block,'S',10,13,6,MUTE)
        para('[ORCID 0009-0001-4167-201X](https://orcid.org/0009-0001-4167-201X)     ·     [Author website](https://www.mattgibson.net)     ·     [Replication files]('+url+')','S',9,12,11,SEA)
    elif block.startswith('## '):
        para(block[3:],'B',12.4,16,5,SEA,4)
    elif block.startswith('> '):
        rect(M,y,L,31,SOFT);rect(M,y,3,31,SEA)
        txt(W/2,y+20,block[2:],11,'B',DARK,'center');y+=41
    elif block.startswith('|'):
        rows=[[x.strip() for x in r.strip('|').split('|')] for r in block.splitlines() if not r.startswith('|---')]
        table(rows,{2:[.43,.13,.14,.15,.15],4:[.37,.21,.21,.21],5:[.46,.138,.15,.13,.122]}[page],20.5,highlight=2 if page==5 else None)
    elif block=='<!-- figure: split -->':split()
    elif block=='<!-- figure: prefix -->':prefix()
    elif block.startswith('<!-- table:'):
        israre='rare' in block
        with (ROOT/('rare_matches.csv' if israre else 'john_cases.csv')).open(encoding='utf8') as f:
            items=list(csv.reader(f))[1:]
        if israre:
            rows=[['U','k','V','W','Shared lemma','Uses']]+[r[:4]+[r[-1],r[7]] for r in items]
            table(rows,[.167,.064,.17,.18,.28,.139],21,(0,2,3,4),len(items))
        else:
            rows=[['U','k','V','W','P score','V score']]+[r[:4]+[f'{int(r[j]):,}' for j in (4,6)] for r in items]
            table(rows,[.185,.07,.19,.195,.18,.18],21,(0,2,3),len(items))
    elif re.match(r'^\[\d\]',block):para(block,'S',9.3,12.7,7)
    else:para(block)
bad=[]
for page,raw in enumerate(pages,1):
    name,src=raw.strip().split('\n',1)
    name=name[5:-4].strip()
    c.bookmarkPage('p'+str(page))
    c.addOutlineEntry(name,'p'+str(page))
    txt(M,30,'THE LOGOS INVARIANT     /     CU-SHADOW-02',8.4,'B',SEA)
    txt(W-M,30,'Research preprint    /    19 December 2026    /    v1.0',8.3,'S',MUTE,'right')
    line(M,40,W-M,40)
    txt(M,63,name.upper(),9.1,'B',SEA)
    line(M,800,W-M,800)
    txt(M,817,'Matthew Scott Gibson     /     The Shadow and the Source II',8.4,'S',MUTE)
    txt(W-M,817,f'{page}   /   {len(pages)}',8.6,'B',DARK,'right')
    y=76
    for block in re.split(r'\n\s*\n',src.strip()):body(block.strip())
    print(page,round(y),name)
    if y>798:bad.append(page)
    c.showPage()
c.save()
if bad:raise ValueError(f'overflow {bad}')
