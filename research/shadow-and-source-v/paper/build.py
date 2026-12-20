"""Typeset the preprint with ReportLab 4.4.10 and the series' bundled fonts."""
from pathlib import Path
from xml.sax.saxutils import escape
import json, re, csv, math, os
from fractions import Fraction
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor as C
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.pagesizes import letter
os.environ['SOURCE_DATE_EPOCH']='1797768000'
H=Path(__file__).resolve().parents[1]
f=H.parent/'shadow-and-source/paper/fonts'
for name,file in [('I','Inter_400Regular.ttf'),('B','Inter_700Bold.ttf'),('L','Lora_400Regular.ttf'),('D',H.parent/'shadow-and-source-ii/paper/fonts/DejaVuSans.ttf')]:
    fm.registerFont(TTFont(name,str(f/file)))
fm.registerFontFamily('I',normal='I',bold='B')
meta=json.loads((H/'ZENODO_METADATA.json').read_text())
doi=meta['prereserve_doi']['doi']
result=json.loads((H/'results.json').read_text())
W,P=letter
X=52
A=W-2*X
ink='#142E3C'; teal='#006C68'; gold='#AC5B22'; quiet='#455C69'; rule='#C5D6D7'; tint='#EFF6F5'; cream='#FBF3E8'
c=Canvas(str(H/'The_Shadow_and_the_Source_V.pdf'),pagesize=letter,invariant=1,pageCompression=1)
c.setTitle(meta['title'])
c.setAuthor('Matthew Scott Gibson')
c.setSubject('Preprint, version 1.0. DOI '+doi)
c.setKeywords(', '.join(meta['keywords']))
c.setCreator('The Logos Invariant / Study V')
def txt(x,y,s,font='I',sz=10,col=ink,align='left',url=None):
    c.setFont(font,sz);c.setFillColor(C(col))
    w=fm.stringWidth(s,font,sz)
    x-=w*dict(left=0,right=1,center=.5)[align]
    assert x>=X-2 and x+w<=W-X+2,(s,x,w)
    c.drawString(x,P-y,s)
    if url:c.linkURL(url,(x,P-y-2,x+w,P-y+sz),relative=0)
def line(x,y,x2,y2,col=rule,width=.7):
    c.setStrokeColor(C(col)); c.setLineWidth(width); c.line(x,P-y,x2,P-y2)
def rect(x,y,w,h,col):
    c.setFillColor(C(col)); c.rect(x,P-y-h,w,h,fill=1,stroke=0)
def circle(x,y,r,col):
    c.setFillColor(C(col));c.circle(x,P-y,r,fill=1,stroke=0)
def rich(s):
    s=escape(s)
    s=re.sub(r'\*\*(.*?)\*\*',r'<font name="B">\1</font>',s)
    s=re.sub(r'`([^`]+)`',r'<font name="D">\1</font>',s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<link href="\2" color="#006C68"><u>\1</u></link>',s)
    return s
def para(s,font='L',size=10.6,lead=15.3,color=ink,align=0):
    return Paragraph(rich(s),ParagraphStyle('text',fontName=font,fontSize=size,leading=lead,textColor=C(color),alignment=align,splitLongWords=0))
def fig(name,t):
    mid=W/2
    if name=='trace':
        rect(X,t,A,101,tint)
        txt(X+13,t+18,'PAGE RECEIPT','B',8.3,quiet)
        txt(X+187,t+18,'OUTPUT MONITOR','B',8.3,quiet)
        txt(X+388,t+18,'DECISION','B',8.3,quiet)
        txt(X+13,t+58,'Click + success','B',11)
        for i,(label,val,color) in enumerate([('2,000 ms active','Verified',teal),('0 ms active','Failed',gold),('Reading absent','Underdetermined',quiet)]):
            y=t+36+i*25
            line(X+115,t+54,X+150,y,color,1)
            circle(X+150,y,2.4,color)
            txt(X+187,y+3,label,'I',9.5)
            line(X+289,y,X+363,y,color,1)
            circle(X+363,y,2.4,color)
            txt(X+388,y+3,val,'B',9.2,color)
    if name=='grid':
        # 1 square for each equally weighted John / Peter offset pair.
        tx=X+120
        for i in range(7):
            txt(X+92,t+39+13*i,('John +%d'%john[i][0]),'B' if not i else 'I',8.5,teal if not i else quiet,'right')
            for j in range(21):
                rect(tx+16*j,t+30+13*i,13,10,teal if not i and j>=2 else('#F1CB9C' if j<2 else '#D4E1E3'))
        for j,k,label in [(0,2,'2'),(2,15,'15 middle'),(17,4,'4 late')]:
            a=tx+j*16;b=a+k*16-3
            txt((a+b)/2,t+14,label,'B',8.7,quiet,'center')
            line(a,t+21,b,t+21,quiet,1)
        txt(X,t+15,'PETER ZONES','B',8.3,quiet)
        txt(X+120,t+137,'Early starts 1–2','B',8.4,gold)
        txt(X+242,t+137,'Link present in 19 of 147 pairs','B',8.6,teal)
    if name=='chart':
        bars=[('Global', 'global_depth5_mean'),('Local', 'local_depth5_mean'),('Global','global_depth6_mean'),('Local','local_depth6_mean'),('Static local','local_static_mean')]
        base=X+140;scale=49
        for i in range(7):
            x=base+scale*i
            line(x,t+8,x,t+128,rule,.55);txt(x,t+142,str(i),'I',8.6,quiet,'center')
        for i,(label,key) in enumerate(bars):
            v=float(Fraction(result[key]));y=t+13+i*22+10*(i>=2)
            if i in [0,2]:txt(X,y+9,('Cap 5' if i==0 else 'Cap 6'),'B',9.4)
            txt(X+56,y+9,label,'I',9.2,quiet)
            col=teal if label=='Global' else (gold if label=='Local' else quiet)
            rect(base,y,scale*v,11,col)
            txt(base+scale*v+7,y+9,'%.3f'%v,'B',9,col)
        line(X,t+55,W-X,t+55,rule)
    if name=='edge':
        for j,label in enumerate(['11D','12D']):
            y=t+21+43*j
            txt(X,y+4,label,'B',10.5)
            for i in range(37):
                x=X+48+i*12.3
                if i==0:line(x,y,x+36*12.3,y,rule,.8)
                if i in [9,12,15,21,24,27]:
                    circle(x,y,4.4,teal if i!=9 else gold)
                    if j==0:txt(x,y-10,str(i),'B',8.8,quiet,'center')
                    if i==9:txt(x,y+16,str(10+j)+' hits','B',8.6,gold,'center')
                else:circle(x,y,1.4,quiet if i in [0,18,36] else rule)
                if j==1 and i in [0,18,36]:txt(x,y+16,str(i),'I',8.3,quiet,'center')
    if name=='voices':
        for k,name in enumerate(['Soprano','Alto','Tenor','Bass']):
            x=X+152+k*99
            txt(x,t+11,name,'B',8.6,quiet,'center')
            for j,chord in enumerate([['B4','D4','A3','G3'],['B4','D4','G3','A2']]):
                y=t+20+24*j
                col=ink if k<2 else (teal if chord[k][0]=='A' else gold)
                rect(x-47,y,94,21,tint if k<2 else (cream if col==gold else '#DAEFEB'))
                txt(x,y+14,chord[k],'B',10,col,'center')
        for j in range(2):txt(X,t+34+24*j,['Setting A','Setting B'][j],'B',9.5)
john=[(int(a['offset']),a) for a in csv.DictReader((H/'john.csv').open())]
def tbl(rows,ratios,size):
    cc=[A*r/sum(ratios) for r in ratios]
    data=[]
    for i,row in enumerate(rows):
        assert len(row)==len(cc),row
        data.append([para(v,'B' if i==0 else 'I',size-.45 if not i else size,size*1.35,('#FFFFFF' if i==0 else ink)) for v in row])
    table=Table(data,colWidths=cc,hAlign='LEFT')
    table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4.7),('BOTTOMPADDING',(0,0),(-1,-1),4.7),('ROWBACKGROUNDS',(0,1),(-1,-1),[tint,'#FFFFFF']),('BACKGROUND',(0,0),(-1,0),C(ink)),('LINEBELOW',(0,-1),(-1,-1),.6,C(rule))]))
    return table
def content(s,z):
    lines=s.splitlines(); blocks=[]
    for l in lines:
        if not l.strip():continue
        if l.startswith('::'):
            cols=list(map(float,l[2:].split())); data=[]
        elif l.startswith('|'):
            data.append([v.strip() for v in l.strip('|').split('|')])
            if len(data)==1:blocks.append(('table',data,cols))
        elif l.startswith('@'):blocks.append(('figure',l[1:],None))
        elif l.startswith('## '):blocks.append(('sub',l[3:],None))
        elif l.startswith('> '):blocks.append(('eq',l[2:],None))
        elif l.startswith('~ '):blocks.append(('caption',l[2:],None))
        elif l.startswith('+ '):blocks.append(('bib',l[2:],None))
        else:blocks.append(('p',l,None))
    built=[]
    for kind,s,cols in blocks:
        if kind=='figure':
            h=dict(trace=101,grid=143,chart=146,edge=87,voices=67)[s]
            built.append((kind,s,h,6));continue
        if kind=='table':obj=tbl(s,cols,9.2*z);gap=9
        elif kind=='sub':obj=para(s,'B',12.4*z,16.7*z,teal);gap=5
        elif kind=='eq':obj=para(s,'D',11.6*z,17*z,ink,1);gap=10
        elif kind=='caption':obj=para(s,'I',8.65*z,12.1*z,quiet);gap=12
        elif kind=='bib':obj=para(s,'I',9.6*z,13.6*z,ink);gap=9
        else:obj=para(s,'L',10.8*z,15.65*z);gap=9
        h=obj.wrap(A-(20 if kind=='eq' else 0),850)[1]
        built.append((kind,obj,h+(14 if kind=='eq' else 0),gap))
    return built
pages=(H/'paper/manuscript.md').read_text(encoding='utf8').strip().split('\n# ')
for no,page in enumerate(pages,1):
    title,body=page.split('\n',1)
    key='page'+str(no)
    c.bookmarkPage(key);c.addOutlineEntry(title,key)
    txt(X,34,'THE LOGOS INVARIANT    /    RESEARCH PREPRINT','B',8.2,teal)
    txt(W-X,34,('20 DECEMBER 2026     /     VERSION 1.0' if no==1 else 'THE SHADOW AND THE SOURCE     /     V'),'B',8.2,quiet,'right')
    line(X,45,W-X,45)
    line(X,748,W-X,748)
    txt(X,766,'Matthew Scott Gibson','I',8,quiet)
    txt(W/2,766,doi,'I',8,teal,'center','https://doi.org/'+doi)
    txt(W-X,766,('%02d    /    %02d'%(no,len(pages))),'B',8.1,quiet,'right')
    if no==1:
        txt(X,93,'The Shadow and the Source V','L',32.5)
        txt(X,128,'Minimum Sufficient Evidence and','L',23,teal)
        txt(X,156,'the Cost of Reconstruction','L',23,teal)
        txt(X,191,'Matthew Scott Gibson','B',12)
        txt(W-X,191,'MattGibson.net','I',9.4,teal,'right','https://www.mattgibson.net')
        txt(X,209,'Crimson University  ·  Crimson Symphony Media LLC','I',9.7,quiet)
        txt(W-X,209,'DOI  '+doi,'I',9.4,teal,'right','https://doi.org/'+doi)
        line(X,225,W-X,225);top=240
    else:
        txt(X,84,'%02d'%(no-1),'B',13,gold)
        fs=min(24,466/fm.stringWidth(title,'L',1))
        txt(X+34,85,title,'L',fs)
        top=107
    avail=730-top
    for v in range(104,84,-1):
        z=v/100
        parts=content(body,z);used=sum(p[2] for p in parts);gaps=sum(p[3] for p in parts[:-1])
        if used+gaps*.94<avail:break
    scale=min(1.75,(avail-used)/gaps)
    print(no,title,'font',round(z*10.8,2),'end',round(top+used+gaps*scale),'gap',round(scale,2))
    if scale<.69:raise ValueError('Overfull '+title)
    for kind,obj,h,gap in parts:
        if kind=='figure':fig(obj,top)
        elif kind=='eq':
            rect(X,top,A,h,tint);rect(X,top,2.25,h,teal)
            obj.drawOn(c,X+10,P-top-h+7)
        else:obj.drawOn(c,X,P-top-h)
        top+=h+gap*scale
    c.showPage()
c.save()
