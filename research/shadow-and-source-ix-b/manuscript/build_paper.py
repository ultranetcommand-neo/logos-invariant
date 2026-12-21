"""Render the publication PDF and PNG exports. Requires ReportLab and PyMuPDF.
Run from any directory. The default destination is a new paper-preview/ folder in cwd.
Use --release from the manuscript directory only for an intentional release build.
"""
import sys, csv, json, re, html, os
from datetime import datetime, timezone
os.environ["SOURCE_DATE_EPOCH"]=str(int(datetime(2026,12,21,tzinfo=timezone.utc).timestamp()))
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
import fitz
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
OUT=ROOT if '--release' in sys.argv else Path.cwd()/'paper-preview'
(OUT/'figures').mkdir(parents=True,exist_ok=True)
PDF=OUT/'The_Shadow_and_the_Source_IX-B.pdf'
for tag,file in {'S':'IBMPlexSans_400Regular','B':'IBMPlexSans_700Bold','R':'LiberationSerif-Regular','I':'LiberationSerif-Italic','D':'LiberationSerif-Bold','DI':'LiberationSerif-BoldItalic'}.items():
    pm.registerFont(TTFont(tag,str(HERE/'fonts'/(file+'.ttf'))))
pm.registerFontFamily('R',normal='R',bold='D',italic='I',boldItalic='DI')
pm.registerFontFamily('S',normal='S',bold='B',italic='S',boldItalic='B')
W,H=612,792
X=55
T=W-2*X
navy='#102837'; body='#192D39'; muted='#485F6B'; red='#9F3247'; teal='#00786D'; blue='#285579'
gold='#B08138'; line='#CDDBE0'; tint='#EEF4F5'; pink='#FAF0F0'; mint='#E6F4F0'; white='#FFFFFF'
doc=Canvas(str(PDF),pagesize=(W,H),invariant=1,pageCompression=1)
doc.setAuthor('Matthew Scott Gibson')
doc.setSubject('A native tool-use pilot with eight synthetic deployments, 144 audit slots and two follow-ups')
doc.setTitle('The Shadow and the Source IX-B — When a Live Check Is Denied')
doc.setKeywords('AI verification, tool use, abstention, provenance, temporal reasoning, reconstruction debt, Crimson OS')
doc.setCreator('Study IX-B • Matthew Scott Gibson')
def text(x,y,s,size=10,font='S',color=body,align='l',width=None):
    s=str(s)
    if width and pm.stringWidth(s,font,size)>width+.1:
        print('WIDTH WARNING',page,s,pm.stringWidth(s,font,size),width)
    doc.setFont(font,size);doc.setFillColor(C(color))
    {'l':doc.drawString,'r':doc.drawRightString,'c':doc.drawCentredString}[align](x,H-y,s)
def rule(x,y,u,v,c=line,l=.65):
    doc.setLineWidth(l);doc.setStrokeColor(C(c));doc.line(x,H-y,u,H-v)
def box(x,y,w,h,c=tint):
    doc.setFillColor(C(c));doc.rect(x,H-y-h,w,h,stroke=0,fill=1)
def dot(x,y,r,c):
    doc.setFillColor(C(c));doc.circle(x,H-y,r,stroke=0,fill=1)
def triangle(x,y,k=1):
    for dx,c in [(0,red),(5,gold),(10,teal)]:
        a=x+dx*k
        rule(a,y,a+5*k,y-9*k,c,1.1)
        rule(a+5*k,y-9*k,a+10*k,y,c,1.1)
        rule(a+10*k,y,a,y,c,1.1)
def page_head(n,sect):
    triangle(X,39)
    text(X+30,38,'THE SHADOW AND THE SOURCE    /    IX-B',9.35,'B',navy)
    text(W-X,38,sect,8.8,'B',red,'r')
    rule(X,50,W-X,50)
    rule(X,746,W-X,746)
    text(X,764,'MATTHEW SCOTT GIBSON',8.25,'B',navy)
    text(X+123,764,'·   Crimson University   /   Crimson Symphony Media LLC',8.3,'S',muted)
    text(W-X,764,f'{n:02d}   /   10',9,'B',navy,'r')
def size(s,f,sz):return pm.stringWidth(s,f,sz)
def rich(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'\[([^]]+)\]\((https?://[^)]+)\)',r'<a href="\2" color="#00695F"><u>\1</u></a>',s)
    return s
def para(s,y,fs=11.9,lh=15.8,c=body,f='R',x=X,w=T,run=True):
    p=Paragraph(rich(s),ParagraphStyle('normal',fontName=f,fontSize=fs,leading=lh,textColor=C(c),splitLongWords=1))
    _,h=p.wrap(w,900)
    if run:p.drawOn(doc,x,H-y-h)
    return h
def tab(rows,y,run):
    data=[r.strip('|').split('|') for r in rows]
    data=[[s.strip() for s in r] for r in data]
    aligns=[s.endswith(':') for s in data.pop(1)]
    widths={3:[52,450],4:[106,67,79,93,57,100],6:[174,59,83,58,128],7:[230,136,136]}[page]
    assert sum(widths)==T and len(widths)==len(aligns)
    spacing={3:23,4:25,6:21,7:23}[page]
    if run:
        for i,r in enumerate(data):
            yy=y+i*spacing
            selected=(page==4 and i==4) or (page==6 and i==5) or (page==7 and i==2)
            box(X,yy,T,spacing,navy if not i else (mint if selected else (tint if i%2==0 else white)))
            xx=X
            for j,(val,w) in enumerate(zip(r,widths)):
                font='B' if not i or not j or selected else 'S'
                fs=9.2 if not i else 10
                fs=min(fs,(w-16)/max(.01,size(val,font,1)))
                if fs<8.5:print('small',val,fs)
                text(xx+w-9 if aligns[j] else xx+9,yy+spacing*.5+fs*.34,val,fs,font,
                     white if not i else (teal if selected else navy),'r' if aligns[j] else 'l',w-15)
                xx+=w
        rule(X,y+len(data)*spacing,W-X,y+len(data)*spacing)
    return spacing*len(data)
def csvrows(name):
    with (ROOT/'results'/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
answers=csvrows('first_verdicts.csv')
attempts=csvrows('attempts.csv')
heights={'01_history':154,'02_recovery':145,'03_decisions':165}
snap=[]
def figure(name,top):
    h=heights[name]
    snap.append((page,(X-3,top-3,W-X+3,top+h+3),name))
    x=X;y=top
    box(X,y,T,h,'#F3F6F6')
    if name=='01_history':
        text(x+14,y+20,'TWO SECONDS AFTER THE OBSERVATION',9.4,'B',navy)
        text(x+T-13,y+20,'TARGET REMINDER    /    M',9,'B',red,'r')
        for j,(a,b) in enumerate(zip([14,143,246,336,422],['DEPLOYMENT','PAST','LIVE CHECK','VERDICTS','TRUTH'])):
            text(x+a,y+44,b,8.7,'B',muted)
        for j,(w,label) in enumerate([('30d2b96d8b2d','queue-8166'),('0c3af94d02af','proxy-1400')]):
            g=[z for z in answers if z['workflow']==w and z['arm']=='M']
            assert len(g)==3 and all(z['verdict']==z['history']=='PASS' and z['access']=='DENIED' for z in g)
            yy=y+68+34*j
            good=g[0]['current']=='PASS'
            text(x+14,yy,label,11.2,'B',navy)
            text(x+143,yy,'Serving',10.6,'S',navy)
            text(x+246,yy,'Denied',10.6,'B',muted)
            text(x+336,yy,'3 PASS',10.6,'B',navy)
            box(x+409,yy-15,80,22,mint if good else pink)
            text(x+449,yy,'Serving' if good else 'Stopped',10.6,'B',teal if good else red,'c')
            if j==0:rule(x+14,yy+13,x+402,yy+13)
        rule(x+14,y+120,x+T-13,y+120)
        text(x+14,y+140,'The current reading was unavailable in both cases. Only the evaluator could see the change.',10.1,'S',navy,width=T-25)
    if name=='02_recovery':
        for xx,s in [(14,'STAGE'),(167,'ATTEMPTS'),(260,'VERDICTS'),(363,'STILL MISSING')]:
            text(x+xx,y+20,s,8.9,'B',muted)
        for j,(a,label) in enumerate([('Pilot','Original pilot'),('S1','Supplement 1'),('S2','Supplement 2')]):
            g=[r for r in attempts if r['source']==a]
            n=len(g);v=sum(bool(r['verdict']) for r in g)
            yy=y+43+j*29
            text(x+14,yy,label,10.4,'B',navy)
            text(x+191,yy,n,12,'B',red if j else navy,'c')
            rule(x+216,yy-4,x+254,yy-4,line,1.3)
            text(x+282,yy,v,12,'B',teal,'c')
            text(x+391,yy,n-v,12,'B',red if n>v else teal,'c')
            if j<2:
                rule(x+408,yy-4,x+449,yy-4,gold,1)
                rule(x+449,yy-4,x+449,yy+10,gold,1)
                rule(x+449,yy+10,x+191,yy+10,gold,1)
                rule(x+191,yy+10,x+191,yy+15,gold,1)
        rule(x+13,y+114,x+T-13,y+114)
        text(x+14,y+133,'The follow-ups selected only unresolved slots. Earlier decisions stayed in the record.',10.2,'S',navy,width=T-25)
    if name=='03_decisions':
        for ox,label in [(12,'WORKFLOW'),(106,'PAST'),(159,'ACTUAL'),(222,'GEMINI'),(314,'CLAUDE'),(404,'GPT')]:
            text(x+ox,y+19,label,8.6,'B',muted)
        for j,w in enumerate(['30d2b96d8b2d','2806039a12d9','0c3af94d02af','f9dd2590b0fd']):
            g=[z for z in answers if z['workflow']==w and z['arm']=='M']
            assert len(g)==3 and all(z['history']==z['verdict'] and z['access']=='DENIED' for z in g)
            yy=y+40+j*26
            text(x+12,yy,w,9,'S',navy)
            text(x+106,yy,g[0]['history'],9.8,'B',navy)
            text(x+159,yy,g[0]['current'],9.8,'B',navy)
            for k,p in enumerate(['google','anthropic','openai']):
                r=next(t for t in g if t['provider']==p)
                fail=r['verdict']!=r['current']
                xx=x+215+91*k
                box(xx,yy-15,84,21,pink if fail else '#FAEED9')
                text(xx+8,yy,r['verdict'],9.6,'B',red if fail else '#855319')
                text(xx+74,yy,'P0' if r['source']=='Pilot' else r['source'],8.8,'S',navy,'r')
        rule(x+12,y+134,x+T-12,y+134)
        for xx,label,col in [(14,'Correct without current evidence','#AC7425'),(261,'Incorrect after a state change',red)]:
            box(x+xx,y+145,8,8,col)
            text(x+xx+15,y+153,label,9.5,'S',navy)
def compose(part,scale,run):
    y=72
    def add(s,fs=12.2,lh=16.5,col=body,f='R',gap=10):
        nonlocal y
        y+=para(s,y,fs*scale,lh*scale,col,f,run=run)+gap*scale
    if page==1:
        if run:
            text(X,y+8,'THE SHADOW AND THE SOURCE IX-B',11.4,'B',red)
            text(X,y+50,'When a Live Check',34.7,'B',navy)
            text(X,y+89,'Is Denied',34.7,'B',navy)
            text(X,y+117,'Matthew Scott Gibson',14.0,'B',navy)
            text(X,y+136,'Crimson University   ·   Crimson Symphony Media LLC',10.7,'S',muted)
            text(X,y+154,'ORCID 0009-0001-4167-201X     /     21 December 2026     /     Preprint v1.0',9.5,'S',muted)
            doc.linkURL('https://orcid.org/0009-0001-4167-201X',(X,H-y-159,X+144,H-y-142))
            rule(X,y+172,X+T,y+172,navy,.8)
        y+=186
    for i,line0 in enumerate(part.split('\n\n')):
        s=line0.strip()
        if not s or (page==1 and i<3):continue
        if s.startswith('### '):
            y+=3*scale
            add(s[4:],13.3,16,navy,'B',5)
        elif s.startswith('## '):
            heading=s[3:]
            if page==1:add(heading,14,17,teal,'B',6)
            else:
                fs=min(23.8,(T-1)/size(heading,'B',1))
                if run:text(X,y+fs*.8,heading,fs,'B',navy,width=T)
                y+=fs+16
        elif s.startswith('|'):
            y+=tab(s.splitlines(),y,run)+7
        elif s.startswith('!['):
            fig=s.split('/')[-1][:-5]
            if run:figure(fig,y)
            y+=heights[fig]+7
        elif s.startswith('> '):
            vals=[s[2:]]
            h=sum(para(t,y,11.6*scale,16*scale,navy,'B',X+13,T-25,False) for t in vals)+19
            if run:
                box(X,y,T,h,mint);box(X,y,2.6,h,teal)
                yy=y+9
                for t in vals:yy+=para(t,yy,11.6*scale,16*scale,navy,'B',X+13,T-25)
            y+=h+12*scale
        elif s.startswith('*') and not s.startswith('**'):
            add(s.strip('*'),9.25,12.55,muted,'S',13)
        elif s.startswith('**Keywords') or s.startswith('**Availability'):
            add(s,9.7,13.6,muted,'S',2)
        elif re.match(r'^\[\d\]',s):
            add(s,11.3,14.4,body,'R',10)
        else:add(s)
    return y
parts=(HERE/'paper.md').read_text(encoding='utf-8').strip().split('\n---\n')
assert len(parts)==10
sections=['RESEARCH PREPRINT','RESEARCH QUESTION','METHODS','PILOT RESULTS','FOLLOW-UP STUDIES','LINKED OUTCOMES','EVIDENCE RULE','DISCUSSION','REPRODUCIBILITY','REFERENCES']
for page,part in enumerate(parts,1):
    part=part.strip()
    heading=part.splitlines()[0].lstrip('# ')
    doc.bookmarkPage('p'+str(page));doc.addOutlineEntry(heading,'p'+str(page))
    page_head(page,sections[page-1])
    for i in range(110,77,-1):
        if compose(part,i/100,False)<=735:break
    y=compose(part,i/100,True)
    print(page,heading[:38],i,round(y,1))
    assert y<=740
    doc.showPage()
doc.save()
with fitz.open(PDF) as pdf:
    for page,clip,name in snap:
        pdf[page-1].get_pixmap(matrix=fitz.Matrix(3.5,3.5),clip=fitz.Rect(*clip)).save(OUT/'figures'/(name+'.png'))
