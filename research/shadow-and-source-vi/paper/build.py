"""Typeset the preprint with ReportLab 4.4.10 and the series' bundled fonts."""
from argparse import ArgumentParser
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
parser=ArgumentParser(description=__doc__)
parser.add_argument('--doi', action='store_true',
                    help='Write a separate reading copy with the Zenodo version DOI on page one')
with_doi=parser.parse_args().doi
H=Path(__file__).resolve().parents[1]
f=H.parent/'shadow-and-source/paper/fonts'
for name,file in [('I','Inter_400Regular.ttf'),('B','Inter_700Bold.ttf'),('L','Lora_400Regular.ttf'),('D',H.parent/'shadow-and-source-ii/paper/fonts/DejaVuSans.ttf')]:
    fm.registerFont(TTFont(name,str(f/file)))
fm.registerFontFamily('I',normal='I',bold='B')
meta=json.loads((H/'ZENODO_METADATA.json').read_text(encoding='utf-8'))
base='https://github.com/ultranetcommand-neo/logos-invariant/tree/ea13c827c3ae847105be4bb458e70c374235516a/research/shadow-and-source-vi'
W,P=letter
X=52
A=W-2*X
ink='#142E3C'; teal='#006C68'; gold='#AC5B22'; quiet='#455C69'; rule='#C5D6D7'; tint='#EFF6F5'; cream='#FBF3E8'
name='The_Shadow_and_the_Source_VI_DOI.pdf' if with_doi else 'The_Shadow_and_the_Source_VI.pdf'
c=Canvas(str(H/name),pagesize=letter,invariant=1,pageCompression=1)
c.setTitle(meta['title'])
c.setAuthor('Matthew Scott Gibson')
c.setSubject('Preprint, version 1.0. Three experiments on evidence preservation in model-assisted software audits')
# The repository PDF predates the addition of this keyword on Zenodo.
keywords=[k for k in meta['keywords'] if with_doi or k!='AI Safety']
c.setKeywords(', '.join(keywords))
c.setCreator('The Logos Invariant / Study VI')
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
blue='#326886'
rust='#AB452B'
def rows(file):
    with (H/'browse'/file).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def fig(name,t):
    if name=='witness':
        rect(X,t,A,129,tint)
        for off,lab in [(12,'LIVE AFTER LOSS'),(175,'BUILD'),(259,'EARLIER RECORD'),(406,'SUPPORTED')]:
            txt(X+off,t+17,lab,'B',8,quiet)
        txt(X+12,t+69,'M M M M U','B',12,ink)
        txt(X+12,t+85,'72B proposed PASS','I',8.7,quiet)
        for j,(case,v,out,color) in enumerate([('01','M','PASS',teal),('22','X','FAIL',rust),('18','U','HOLD',quiet),('14','U','HOLD',quiet)]):
            y=t+36+j*26
            line(X+108,t+73,X+151,y-3,color,.85)
            circle(X+151,y-3,2.5,color)
            txt(X+175,y,'H05-'+case,'B',9.5)
            txt(X+259,y,'M M M M','I',10.2)
            rect(X+317,y-12,17,16,'#FFFFFF')
            txt(X+325.5,y,v,'B',10.4,color,'center')
            line(X+346,y-3,X+392,y-3,color,.9)
            txt(X+406,y,out,'B',10,color)
    if name=='cost':
        d=rows('pack_1_scaling_analysis/paired_differences.csv')
        q=[v for v in d if '32B' in v['model'] and v['comparison']=='R-S' and v['metric']=='total_tokens' and v['depth']!='all']
        for x,s,col in [(X+95,'On demand',blue),(X+203,'Signed',teal)]:
            rect(x,t+3,9,9,col)
            txt(x+14,t+11,s,'I',8.7)
        txt(W-X,t+11,'Tokens per audit','B',8.4,quiet,'right')
        for i,r in enumerate(q):
            y=t+22+27*i
            txt(X,y+14,r['depth']+(' stage' if i==0 else ' stages'),'B',9.4)
            for j,(k,col) in enumerate([('first',blue),('second',teal)]):
                v=float(r[k]);w=0.176*v
                rect(X+95,y+11*j,w,8,col)
                txt(X+101+w,y+7.5+11*j,f'{v:,.2f}','B',8.2,col)
    if name=='positions':
        d=rows('pack_2_positions_analysis/actions.csv')
        for i,(m,a) in enumerate([('4B','L0'),('4B','T0'),('72B','L0'),('72B','T0')]):
            x=X+3+127*i
            txt(x+60,t+10,m+('   list' if a=='L0' else '   list + totals'),'B',9.4,ink,'center')
            subset=[r for r in d if m in r['model'] and r['arm']==a and r['kind']=='U']
            assert len(subset)==55
            for r in subset:
                xx=x+10*int(r['position']); yy=t+18+10*(int(r['depth'])-1)
                assert r['decision'] in 'PH'
                rect(xx,yy,8.6,8.6,rust if r['decision']=='P' else '#CBDDDF')
            txt(x+60,t+132,str(sum(r['decision']=='P' for r in subset))+' / 55 approved','B',9,quiet,'center')
        for x,label,col in [(X+176,'PASS',rust),(X+261,'HOLD','#CBDDDF')]:
            rect(x,t+147,9,9,col);txt(x+14,t+155,label,'B',8.4,quiet)
    if name=='coverage':
        for j,(lab,nums) in enumerate([('Original',[40,32,28]),('After loss',[0,6,94]),('Fresh',[40,32,28]),('Expired',[0,6,94])]):
            x=X+86;y=t+24*j
            txt(X,y+13,lab,'B',9.4)
            for n,col in zip(nums,[teal,rust,'#DCE6EA']):
                if n:
                    rect(x,y,4.2*n,18,col)
                    txt(x+2.1*n,y+12.5,str(n),'B',9.4,ink if col=='#DCE6EA' else '#FFFFFF','center')
                    x+=4.2*n
        for x,l,col in [(X+86,'PASS',teal),(X+168,'FAIL',rust),(X+245,'HOLD','#DCE6EA')]:
            rect(x,t+103,9,9,col);txt(x+14,t+111,l,'B',8.5,quiet)
    if name=='design':
        for i,(lab,act,question,example,col) in enumerate([
            ('01    BEFORE THE WRITE','Authorize','Is this action allowed?','Reject or dispatch',blue),
            ('02    AT EXECUTION','Observe','What actually happened?','Record the outcome',teal),
            ('03    AT HANDOFF','Verify','What can be claimed?','Pass, fail or hold',rust)]):
            x=X+174*i
            rect(x,t,160,101,tint)
            rect(x,t,160,2,col)
            txt(x+9,t+19,lab,'B',7.7,col)
            txt(x+9,t+43,act,'B',13)
            txt(x+9,t+62,question,'I',9)
            txt(x+9,t+87,example,'B',8.9,col)
            if i<2:txt(x+167,t+54,'›','B',15,quiet,'center')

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
            h=dict(witness=129,cost=131,positions=160,coverage=117,design=105)[s]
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
    txt(W-X,34,('20 DECEMBER 2026     /     VERSION 1.0' if no==1 else 'THE SHADOW AND THE SOURCE     /     VI'),'B',8.2,quiet,'right')
    line(X,45,W-X,45)
    line(X,748,W-X,748)
    txt(X,766,'Matthew Scott Gibson','I',8,quiet)
    txt(W/2,766,'Study VI    /    Evidence at ea13c82','I',8,teal,'center',base)
    txt(W-X,766,('%02d    /    %02d'%(no,len(pages))),'B',8.1,quiet,'right')
    if no==1:
        txt(X,93,'The Shadow and the Source VI','L',32.5)
        txt(X,128,'Intelligence, Evidence, and the','L',23,teal)
        txt(X,156,'Authority to Verify','L',23,teal)
        if with_doi:
            txt(W-X,156,'doi.org/'+meta['doi'],'B',10.5,teal,'right','https://doi.org/'+meta['doi'])
        txt(X,191,'Matthew Scott Gibson','B',12)
        txt(W-X,191,'MattGibson.net','I',9.4,teal,'right','https://www.mattgibson.net')
        txt(X,209,'Crimson University  ·  Crimson Symphony Media LLC','I',9.7,quiet)
        txt(W-X,209,'ORCID  0009-0001-4167-201X','I',9.1,teal,'right','https://orcid.org/0009-0001-4167-201X')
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
