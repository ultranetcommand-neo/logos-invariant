"""Run from this directory with an input folder and output folder. No network."""
from pathlib import Path
from collections import Counter,defaultdict
import csv,json,re,unicodedata as u,hashlib,sys
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
HERE=Path(__file__).resolve().parent
versions=['KJV','NASB1995','ESV','NIV','NLT']
channels=['Greek']+versions
extra=[('Psalm 34:8','1 Peter 2:3'),('Genesis 1:1','John 1:1')]
def expand(ref):
 name,vs=ref.split(':')
 vs=re.sub('[ab]','',vs)
 return [[name+':'+str(i) for i in range(int(part.split('-')[0]),int(part.split('-')[-1])+1)] for part in vs.split(', ')]
def unique(seq): return list(dict.fromkeys(seq))
def collapse(a): return [x for block in a for x in block]
def cross(ref):
 b,cv=ref.rsplit(' ',1)
 c,v=map(int,cv.split(':'))
 if b=='Genesis':return 'Gen.'+str(c)+'.'+str(v),('GEN',str(c),str(v))
 assert b=='Psalm'
 vv=v+(2 if c==51 else 1 if c in {4,5,8,18,19,22,31,34,36,40,41,44,45,53,68,69,89,102,140} else 0)
 gc=c if c<=8 else 9 if c==10 else 115 if c==116 else c-1
 gv=vv+21 if c==10 else vv-9 if c==116 else vv
 return f'Ps.{c}.{vv}',('PSA',str(gc),str(gv))
def norm(text):
 return ''.join(x for x in u.normalize('NFD',text.lower()) if not u.combining(x)).replace('ς','σ').replace('’',"'")
def tokens(text,k):
 a=norm(text)
 return re.findall('[α-ω]+',a) if k=='Greek' else re.findall("[a-z]+(?:'[a-z]+)*|[0-9]+",a)
def spans(ref,d,k):
 return [tokens(' '.join(d[x] for x in block),k) for block in expand(ref)]
def run(a,b):
 return max(SequenceMatcher(None,x,y,autojunk=False).find_longest_match().size for x in a for y in b)
def read(p):return json.loads(p.read_text(encoding='utf8'))
def table(path,rows):
 with path.open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def study(src,dest):
 dest.mkdir(exist_ok=True,parents=True)
 pairs=[(d['ot'],d['nt']) for d in csv.DictReader((HERE/'index.tsv').open(),delimiter='\t')]
 assert len(pairs)==len(set(pairs))==124
 OT=unique(o for o,n in pairs);NT=unique(n for o,n in pairs)
 steps=unique(x for o,n in pairs+extra for x in collapse(expand(o)))
 heb={}; first={}
 for file in ['Ps.xml','Gen.xml']:
  for el in ET.parse(src/file).iterfind('.//{*}verse'):
   if el.get("osisID").startswith("Ps.119."):
    x=el.find("{*}w")
    first[int(el.get("osisID").split(".")[2])]=(x.text,x.get("morph"))
   heb[el.get('osisID')]=[''.join(re.findall('[א-ת]',x.text or '')) for x in el.findall('{*}w')]
 lxx=read(src/'grcbrent.json')
 books='Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation'.split('|')
 nt=defaultdict(list)
 taste={}
 for p in sorted(src.glob('*-morphgnt.txt')):
  for line in p.read_text(encoding='utf8').splitlines():
   rid,_,_,_,wd,_,lemma=line.split()
   ref=f'{books[int(rid[:2])-1]} {int(rid[2:4])}:{int(rid[4:])}'
   nt[ref].append(wd)
   if lemma=='γεύομαι':taste[ref]=wd
 assert len(nt)==7927 and len(taste)==15
 d=read(src/'english.json')
 d['Greek']={x:' '.join(v) for x,v in nt.items()}
 bridge=[]
 for ref in steps:
  h,(b,c,v)=cross(ref)
  he=heb[h];gr=d['Greek'][ref]=lxx[b][c][v]
  # Consonantal spelling in a single surface token. Hebrew prefixes remain attached.
  names=sum(bool(re.fullmatch('[ובכלמהש]*יהוה',t)) for t in he)
  gy=sum(t in {'κυριοσ','κυριου','κυριω','κυριον','κυριε'} for t in tokens(gr,'Greek'))
  row=dict(english_reference=ref,hebrew=h,septuagint=f'{b}.{c}.{v}',hebrew_tokens=len(he),greek_tokens=len(tokens(gr,'Greek')),yhwh=names,kyrios=gy)
  for k in versions:row[k+'_lord']=len(re.findall(r"\blord\b",d[k][ref].lower()))
  bridge.append(row)
 table(dest/'alignment.csv',bridge)
 acro=read(src/'acro.json')
 init={'Hebrew':[heb['Ps.119.'+str(i)][0][0] for i in range(1,177)]}
 init['Greek']=[tokens(lxx['PSA']['118'][str(i)],'Greek')[int(i==1)][0] for i in range(1,177)]
 for k in versions: init[k]=[tokens(acro[k]['Ps-119-'+str(i)],k)[0][0] for i in range(1,177)]
 assert ''.join(init['Hebrew'])==''.join(x*8 for x in 'אבגדהוזחטיכלמנסעפצקרשת')
 table(dest/'acrostic.csv',[{'verses':f'{i+1}-{i+8}',**{k:''.join(v[i:i+8]) for k,v in init.items()}} for i in range(0,176,8)])
 special=[]
 for i in list(range(9,17))+list(range(41,49)):
  word,tag=first[i]
  special.append(dict(verse=i,hebrew=''.join(re.findall('[א-ת/]',word)),prefix_type=tag.split('/')[0],greek=lxx['PSA']['118'][str(i)].split()[0],**{k:init[k][i-1] for k in versions}))
 table(dest/'stanza_openings.csv',special)
 heb_map=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',list(range(1,10))+list(range(10,100,10))+[100,200,300,400]))
 greek_map=dict(zip('αβγδεϛζηθικλμνξοπϟρστυφχψωϡ',list(range(1,10))+list(range(10,100,10))+list(range(100,1000,100))))
 opening=[]
 for k in ['Hebrew']+channels:
  for ref in ['Genesis 1:1','John 1:1']:
   if k=='Hebrew' and ref.startswith('John'):continue
   if k=='Hebrew':
    ws=heb['Gen.1.1']
    cs=''.join(ws).translate(str.maketrans('ךםןףץ','כמנפצ'))
    scheme='Hebrew standard';num=sum(heb_map[x] for x in cs)
   elif k=='Greek':
    ws=tokens(d[k][ref],k);cs=''.join(ws)
    # Count subscript as iota in this separate numerical diagnostic.
    sub=u.normalize('NFD',d[k][ref]).count(chr(0x345))
    scheme='Greek with iota subscript';num=sum(greek_map[x] for x in cs)+10*sub
   else:
    ws=tokens(d[k][ref],k);cs=''.join(ws)
    scheme='English reverse';num=sum(123-ord(x) for x in cs)
   opening.append(dict(channel=k,reference=ref,words=len(ws),letters_excluding_subscript=len(cs),scheme=scheme,value=num))
 table(dest/'opening.csv',opening)
 t=read(src/'taste.json')
 table(dest/'taste.csv',[dict(reference=ref,form=wd,**{k:('noun' if (k,ref) in [('NLT','Luke 14:24'),('NIV','Luke 14:24'),('NLT','1 Peter 2:3')] else 'verb' if re.search(r'\b(?:taste|tastes|tasted|tasting)\b',t[k][ref],re.I) else 'absent') for k in versions}) for ref,wd in taste.items()])
 grid=[dict(ot=o,nt=n) for o,n in [(o,n) for n in NT for o in OT]+extra]
 for k in channels:
  m={ref:spans(ref,d[k],k) for ref in unique([r for pair in pairs+extra for r in pair])}
  assert all(t for x in m.values() for t in x)
  for r in grid:r[k]=run(m[r['ot']],m[r['nt']])
 by={(r['ot'],r['nt']):r for r in grid}
 table(dest/'scores.csv',[by[p] for p in pairs])
 table(dest/'controls.csv',[by[p] for p in extra])
 table(dest/'candidates.csv',grid[:-len(extra)])
 table(dest/'sources.csv',[dict(filename=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(src.glob('*')) if p.is_file()])
if __name__=='__main__':study(Path(sys.argv[1]),Path(sys.argv[2]))
