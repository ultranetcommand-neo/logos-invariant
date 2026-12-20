"""Exact, finite observation classes. Offline replay or re-extract musical features."""
import argparse, csv, io, hashlib, math, sys, subprocess, urllib.request
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
REV = "7332dd317cbb10dab6e51f2bd7e53392d7865681"
URL = f"https://raw.githubusercontent.com/lamm-mit/Protein-Music-Listening/{REV}/site/Chorales/Scores.zip"
SHA = "d71b9009d4c11fe36ebb3c2109be1a97b543d431a59f7f15d7b6c1f68ebbc3f8"
GOLD = "6dfeac44b15206a7dfac3dccd370a9f5112567755920c508cff35811e397b3f7"
CELLS = tuple(i for i in range(1,36) if i != 18)
TARGET = (9,12,15,21,24,27)
if not __debug__: raise RuntimeError("Enable assertions.")

def csv_text(data):
    s = io.StringIO()
    writer = csv.DictWriter(s,fieldnames=list(data[0]),lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    return s.getvalue()

def checkfile(name, rows, write):
    path=HERE/name
    val=csv_text(rows)
    if write:path.write_text(val,encoding='utf8')
    else:assert path.read_text(encoding='utf8')==val, name

def models():
    # All layers of complete nonempty proper faces are optional. Each layer costs >= n.
    for n in range(2,2081):
        options = range(1,n) if math.comb(n,2)<=2080 else (1,n-1)
        found=[]
        def search(start,total,layers):
            if total==2080:
                found.append(layers)
                return
            for i in range(start,len(options)):
                k=options[i]
                new=total+math.comb(n,k)
                if new<=2080: search(i+1,new,layers+(k,))
        search(0,0,())
        for layers in sorted(found):yield n,layers

def geometry(gold=None):
    data=[]
    for i,(n,K) in enumerate(models(),1):
        hits=Counter()
        for k in K:
            m=math.comb(n-2,k-1)
            hits[18-Fraction(18,k)]+=m
            hits[18+Fraction(18,k)]+=m
            hits[18]+=math.comb(n,k)-2*m
        assert sum(hits.values())==2080
        sites=tuple(j for j in CELLS if hits[j])
        exact=tuple(sorted(p for p in hits if hits[p] and p!=18))
        assert tuple(sorted(18/(18-p) for p in exact if p<18))==K
        data.append(dict(model=i,vertices=n,layers=" ".join(map(str,K)),sites=" ".join(map(str,sites)),
            site9=hits[9],interior=" ".join(str(hits[j]) for j in CELLS),
            grid=" ".join(str(hits[j]) for j in range(37)),
            rational=" ".join(map(str,exact)),off_grid=sum(t for p,t in hits.items() if p.denominator>1)))
    assert len(data)==51
    if gold:
        assert hashlib.sha256(gold.read_bytes()).hexdigest()==GOLD
        orig=list(csv.DictReader(gold.read_text().splitlines()))
        for a,b in zip(data,orig,strict=True):
            assert (a['vertices'],a['layers'],a['sites'],a['site9'],a['off_grid'])==(
               int(b['vertices']),b['ranks'],b['interior_sites'],int(b['count_at_9']),int(b['off_grid']))
        print('PASS all 51 rows agree with the Logos Invariant gold-edge table')
    return data

def parse(medley):
    doc=ET.fromstring(medley)
    voices=doc.findall('part')
    assert len(voices)==4 and all(len(v.findall('measure'))==80 for v in voices)
    assert not any(x.tag in {'transpose','rest','chord','forward','backup'} for x in doc.iter())
    assert {x.text for x in doc.iter('divisions')}=={'24'}
    for i in range(10):
        frames=[]; rhythm=[]
        for voice in voices:
            time=[]; pitches=[]
            for m in voice.findall('measure')[i*8:(i+1)*8]:
                for note in m.findall('note'):
                    p=note.find('pitch')
                    t=int(note.findtext('duration'))
                    midi=12*(int(p.findtext("octave"))+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[p.findtext('step')]+int(p.findtext('alter','0'))
                    time.append((t,tuple(sorted(t.get('type') for t in note.findall('tie')))))
                    pitches.extend([midi]*t)
                assert len(pitches)%96==0
            assert len(pitches)==768
            frames.append(pitches);rhythm.append(tuple(time))
        yield tuple(rhythm),tuple(zip(*frames))

def extract(blob):
    assert hashlib.sha256(blob).hexdigest()==SHA, 'Source hash differs'
    data=[]; seen=defaultdict(dict)
    with ZipFile(io.BytesIO(blob)) as z:
        for medley in range(1,9):
            for ver in ('Bach','Revoicings'):
                a=z.read(f'Medley-{medley:02d}-{ver}.musicxml')
                for j,(time,notes) in enumerate(parse(a),1):
                    idx=(medley-1)*10+j
                    pcs=tuple(tuple(x%12 for x in frame) for frame in notes)
                    bag=tuple(tuple(sorted(frame)) for frame in pcs)
                    support=tuple(tuple(sorted(set(frame))) for frame in bag)
                    descriptors=dict(rhythm=time,classes=support,base=(time,support),
                      counts=(time,bag),ordered=(time,pcs),full=(time,notes))
                    # Class IDs are assigned by exact Python tuple equality.
                    # File name, passage, edition, source links and metadata are excluded.
                    row=dict(passage=idx,edition=ver)
                    for k,desc in descriptors.items():
                        group=seen[k]
                        row[k]=group.setdefault(desc,len(group)+1)
                    data.append(row)
    return sorted(data,key=lambda r:(r['passage'],r['edition']))

def count(rows,field,read):
    groups=defaultdict(list)
    for i,row in enumerate(rows):groups[read(row)].append(i)
    # Each fiber is both a forward set of choices and an inverse candidate list.
    for i,row in enumerate(rows):
        y=read(row)
        candidates=[j for j,x in enumerate(rows) if read(x)==y]
        assert groups[y]==candidates
        rank=candidates.index(i)
        assert groups[y][rank]==i
    N=len(rows);sizes=Counter(map(len,groups.values()))
    h=math.fsum(v*k*math.log2(k) for k,v in sizes.items())/N
    ho=math.fsum(-v*k/N*math.log2(k/N) for k,v in sizes.items())
    assert abs(math.log2(N)-ho-h)<1e-12
    return dict(observation=field,states=N,groups=len(groups),singletons=sizes[1],
       group_size_to_frequency=' '.join(f'{k}:{v}' for k,v in sorted(sizes.items())),
       uniform_conditional_bits=f'{h:.9f}')

def run():
    arg=argparse.ArgumentParser(description=__doc__)
    inp=arg.add_mutually_exclusive_group()
    inp.add_argument('--scores',type=Path)
    inp.add_argument('--fetch',action='store_true')
    arg.add_argument('--gold',type=Path)
    arg.add_argument('--write',action='store_true')
    a=arg.parse_args()
    geo=geometry(a.gold)
    checkfile('geometry.csv',geo,a.write)
    if a.fetch or a.scores:
        blob=a.scores.read_bytes() if a.scores else urllib.request.urlopen(URL,timeout=40).read()
        music=extract(blob)
        checkfile('music_classes.csv',music,a.write)
        print('PASS re-parsed 16 MusicXML medleys, 160 passages')
        if a.scores:subprocess.run([sys.executable,'-B',str(HERE/'voicecheck.py'),str(a.scores)],check=True)
    else:
        with (HERE/'music_classes.csv').open() as f:
            music=[{k:v if k=='edition' else int(v) for k,v in r.items()} for r in csv.DictReader(f)]
        print('OFFLINE saved musical equality classes. Supply --scores to re-parse.')
    assert len(music)==160
    summary=[]
    for key in ['rhythm','classes','base','counts','ordered','full']:
        summary.append(count(music,'music.'+key,lambda x:x[key]))
    for key in ['sites','site9','sites+9','interior','grid','rational']:
        summary.append(count(geo,'geometry.'+key,lambda x: (x['sites'],x['site9']) if key=='sites+9' else x[key]))
    assert [s['groups'] for s in summary]==[80,80,80,159,160,160,13,5,18,20,34,51]
    for k in ('rhythm','classes','base','counts','ordered','full'):
        matches=[a['passage'] for a,b in zip(music[::2],music[1::2]) if a[k]==b[k]]
        assert matches==(list(range(1,81)) if k in ('base','rhythm','classes') else [80] if k=='counts' else [])
    subset=[r for r in geo if r['sites']==' '.join(map(str,TARGET))]
    assert Counter(r['site9'] for r in subset)=={10:4,11:1}
    assert [(r['vertices'],r['layers']) for r in subset if r['site9']==11]==[(13,'2 3 6')]
    assert sum(r['site9']==11 for r in geo)==9
    summary.append(count(subset,'target.site9',lambda x:x['site9']))
    checkfile('summary.csv',summary,a.write)
    print(csv_text(summary))
    print('PASS fiber equality, round trips and uniform entropy identities')
if __name__=='__main__':run()
