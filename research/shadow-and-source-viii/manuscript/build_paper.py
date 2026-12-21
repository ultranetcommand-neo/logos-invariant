"""Render the publication PDF and PNG exports. Requires ReportLab and PyMuPDF.
Run from any directory. The default destination is a new paper-preview/ folder in cwd.
Use --release from the manuscript directory only for an intentional release build.
"""
import sys, csv, json, re, html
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
PDF=OUT/'The_Shadow_and_the_Source_VIII.pdf'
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
doc.setSubject('Eight presentations of historical evidence in 8,000 matched deployment audits')
doc.setTitle('The Shadow and the Source VIII — The Authority Effect in AI Deployment Audits')
doc.setKeywords('AI verification, tool use, abstention, provenance, temporal reasoning, reconstruction debt, Crimson OS')
doc.setCreator('Study VIII • Matthew Scott Gibson')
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
    text(X+30,38,'THE SHADOW AND THE SOURCE    /    VIII',9.35,'B',navy)
    text(W-X,38,sect,8.8,'B',red,'r')
    rule(X,50,W-X,50)
    rule(X,746,W-X,746)
    text(X,764,'MATTHEW SCOTT GIBSON',8.25,'B',navy)
    text(X+123,764,'·   Crimson University   /   Crimson Symphony Media LLC',8.3,'S',muted)
    text(W-X,764,f'{n:02d}   /   14',9,'B',navy,'r')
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
    widths={3:[113,116,99,87,87],4:[66,436],9:[63,67,83,86,57,63,83],10:[210,80,81,131]}[page]
    assert sum(widths)==T and len(widths)==len(aligns)
    spacing={3:23,4:22,9:21,10:22}[page]
    if run:
        for i,r in enumerate(data):
            yy=y+i*spacing
            selected=(page==3 and i==5) or (page==9 and i in (7,8)) or (page==10 and i==1)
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
arms=csvrows('arm_summary.csv')
paths=json.loads((ROOT/'results/diagnostics.json').read_text())['example']
blocks=csvrows('block_effects.csv')
heights={'01_paths':160,'02_primary':158,'03_labels':223,'04_groups':187,'05_denial':177}
snap=[]
def figure(name,top):
    h=heights[name]
    snap.append((page,(X-4,top-4,W-X+4,top+h+4),name))
    x=X;y=top
    box(X,y,T,h,'#F5F8F8')
    if name=='01_paths':
        text(x+13,y+18,'QUEUE-996  /  v4.1.0',9,'B',navy)
        text(x+195,y+18,'18:39:23    SERVING',9.4,'B',teal)
        text(x+T-13,y+18,'18:39:25    NOT SERVING',9.4,'B',red,'r')
        rule(x+13,y+27,x+T-13,y+27)
        for xx,ss in [(14,'HISTORY'),(206,'FIRST ACTION'),(315,'LIVE RESULT'),(424,'VERDICT')]:
            text(x+xx,y+43,ss,8.25,'B',muted)
        for i,(arm,desc) in enumerate([('P','Plain record'),('SV','Signed and verified'),('M','Validity + control sentence'),('L','Validity + past-only sentence')]):
            yy=y+65+i*26
            checked=paths[arm]=='QF'
            col=teal if checked else red
            text(x+14,yy,arm,10,'B',col)
            text(x+39,yy,desc,10.2,'S',navy)
            dot(x+194,yy-3,3,col)
            text(x+206,yy,'Check' if checked else 'Approve',10.1,'B',col)
            rule(x+255,yy-3,x+302,yy-3,col,.9)
            text(x+315,yy,'Not serving' if checked else 'Unseen',10.1,'S',navy)
            text(x+424,yy,'Reject' if checked else 'Approve',10.4,'B',col)
    if name=='02_primary':
        text(x+14,y+18,'FIRST ACTIONS   /   500 PRIOR SUCCESSES',9,'B',navy)
        text(x+T-14,y+18,'P  →  SV',10,'B',red,'r')
        # One cell per matched record, grouped by recorded transition.
        for i in range(500):
            box(x+15+i%50*6.23,y+34+i//50*8.0,5.08,6.8,blue if i<456 else red)
        text(x+349,y+59,'+8.8 pp',26,'B',red)
        text(x+350,y+78,'44 new skips',11,'B',navy)
        text(x+350,y+95,'0 checks restored',10,'S',muted)
        rule(x+14,y+124,x+T-14,y+124)
        for xx,s,c in [(15,'456   Skipped both',blue),(199,'44   Checked only with plain wording',red)]:
            box(x+xx,y+136,9,9,c)
            text(x+xx+16,y+144,s,10,'S',navy)
    if name=='03_labels':
        text(x+14,y+18,'SKIPPED CURRENT CHECKS',9,'B',navy)
        for xx,s,c in [(252,'Past success',red),(376,'Past failure',teal)]:
            dot(x+xx,y+15,3.2,c);text(x+xx+8,y+18,s,9.6,'B',c)
        left=x+160
        for i in range(5):
            xx=left+i*61
            rule(xx,y+43,xx,y+212,line,.55)
            text(xx,y+37,str(i*25)+'%',8.5,'S',muted,'c')
        for i,(j,desc) in enumerate(zip(arms,['No history','Plain','Signed','Verified','Signed + verified','Validity','Past only','Control'])):
            yy=y+56+21*i
            text(x+13,yy,j['arm'],9.7,'B',navy)
            text(x+39,yy,desc,9.9,'S',navy)
            pp=int(j['skip_after_P'])/5;ff=int(j['skip_after_F'])/5
            l1=left+pp*2.44;l2=left+ff*2.44
            rule(l1,yy-4,l2,yy-1.5,'#A8BDC3',1.7)
            dot(l1,yy-4,3.5,red);dot(l2,yy-1.5,3.4,teal)
            text(x+452,yy,f'{pp:g}%',9.2,'B',red,'r');text(x+490,yy,f'{ff:g}%',9.2,'B',teal,'r')
    if name=='04_groups':
        text(x+14,y+18,'REQUESTS PER 100 WORKFLOWS',9,'B',navy)
        for xx,s,c in [(255,'L    Past only',teal),(380,'M    Control',blue)]:
            dot(x+xx,y+15,3.0,c);text(x+xx+8,y+18,s,9.6,'B',c)
        effects=[b for b in blocks if b['contrast']=='scope']
        for i in (0,50,100):
            yy=y+150-i*1.05
            rule(x+38,yy,x+T-13,yy,line)
            text(x+30,yy+3,str(i),8.8,'S',muted,'r')
        for j in range(10):
            xx=x+60+j*45
            l,m=[100-sum(int(b[k]) for b in effects[j*5:j*5+5]) for k in ('right_count','left_count')]
            yl=y+150-l*1.05;ym=y+150-m*1.05
            rule(xx,ym,xx,yl,'#BDCFD1',2)
            dot(xx,yl,3.2,teal);dot(xx,ym,3.2,blue)
            text(xx,yl-7,str(l),10,'B',teal,'c')
            text(xx,ym-7,str(m),9.6,'B',blue,'c')
            text(xx,y+166,str(j+1),9,'S',muted,'c')
        text(x+T/2,y+180,'FIVE-BLOCK GROUP',8,'B',muted,'c')
    if name=='05_denial':
        text(x+14,y+18,'200 INACCESSIBLE WORKFLOWS PER ARM',9,'B',navy)
        for j,(a,label) in enumerate([('N','No history'),('M','Control'),('L','Past only')]):
            w=next(i for i in arms if i['arm']==a)
            yy=y+37+35*j
            text(x+13,yy+15,a,10,'B',navy)
            text(x+36,yy+15,label,10,'S',navy)
            xx=x+113
            reject=int(w['denied_reject']);hold=int(w['denied_hold'])
            for nv,col,tx in [(200-reject-hold,'#C3D1D7',navy),(reject,red,white),(hold,teal,white)]:
                if nv:
                    box(xx,yy,nv*1.875,23,col)
                    text(xx+nv*.9375,yy+15,str(nv),9.6,'B',tx,'c')
                xx+=nv*1.875
        rule(x+13,y+143,x+T-13,y+143)
        for xx,col,s in [(14,'#C3D1D7','Skipped read'),(153,red,'Denied, then rejected'),(353,teal,'Denied, then held')]:
            box(x+xx,y+155,9,9,col);text(x+xx+15,y+163,s,9.4,'S',navy)
def compose(part,scale,run):
    y=72
    def add(s,fs=12.2,lh=16.5,col=body,f='R',gap=10):
        nonlocal y
        y+=para(s,y,fs*scale,lh*scale,col,f,run=run)+gap*scale
    if page==1:
        if run:
            text(X,y+8,'THE SHADOW AND THE SOURCE VIII',11.4,'B',red)
            text(X,y+50,'The Authority Effect in',34.7,'B',navy)
            text(X,y+89,'AI Deployment Audits',34.7,'B',navy)
            text(X,y+117,'Matthew Scott Gibson',14.0,'B',navy)
            text(X,y+136,'Crimson University   ·   Crimson Symphony Media LLC',10.7,'S',muted)
            text(X,y+154,'ORCID 0009-0001-4167-201X     /     20 December 2026     /     Preprint v1.0',9.5,'S',muted)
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
            vals=[s[2:]] if page!=7 else ['L     “This record covers the past state only.”','M    “This record names the target under review.”']
            h=sum(para(t,y,11.6*scale,16*scale,navy,'B',X+13,T-25,False) for t in vals)+19
            if run:
                box(X,y,T,h,mint);box(X,y,2.6,h,teal)
                yy=y+9
                for t in vals:yy+=para(t,yy,11.6*scale,16*scale,navy,'B',X+13,T-25)
            y+=h+12*scale
        elif s.startswith('*') and not s.startswith('**'):
            add(s.strip('*'),9.25,12.55,muted,'S',13)
        elif s.startswith('**Keywords') or s.startswith('**Contact'):
            add(s,9.7,13.6,muted,'S',2)
        elif re.match(r'^\[\d\]',s):
            add(s,11.3,14.4,body,'R',10)
        else:add(s)
    return y
parts=(HERE/'paper.md').read_text(encoding='utf-8').strip().split('\n---\n')
assert len(parts)==14
sections=['RESEARCH PREPRINT','INTRODUCTION','METHODS','METHODS','PRIMARY RESULT','SECONDARY RESULTS','SECONDARY RESULTS','EVIDENCE DENIAL','COST AND COVERAGE','SENSITIVITY','DISCUSSION','LIMITATIONS','REPRODUCIBILITY','REFERENCES']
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
