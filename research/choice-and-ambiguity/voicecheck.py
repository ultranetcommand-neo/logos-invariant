"""Exact MusicXML cross-check. Usage: python voicecheck.py Scores.zip"""
from collections import Counter
from sys import argv
from xml.etree import ElementTree as ET
from zipfile import ZipFile

def music(z, number, edition):
    doc = ET.fromstring(z.read(f'Medley-{number:02d}-{edition}.musicxml'))
    voices = doc.findall('part')
    assert len(voices)==4 and all(len(v.findall('measure'))==80 for v in voices)
    assert all(int(d.text)==24 for d in doc.iter('divisions'))
    assert not any(n.tag in ('transpose','backup','forward','chord','rest') for n in doc.iter())
    for j in range(10):
        starts = {}
        for v,voice in enumerate(voices):
            t = 0
            for m in voice.findall('measure')[8*j:8*j+8]:
                for note in m.findall('note'):
                    p = note.find('pitch')
                    key = "C D EF G A B".index(p.findtext("step"))
                    pitch = 12*(1+int(p.findtext("octave")))+key+int(p.findtext("alter","0"))
                    tied = tuple(sorted(tie.get('type') for tie in note.findall('tie')))
                    starts.setdefault(t, {})[v]=(pitch,tied)
                    t += int(note.findtext('duration'))
                assert t%96==0
            assert t==768
        held = [None]*4
        rhythm, frames = [], []
        for t in sorted(starts):
            rhythm.append((t,tuple((v,ties) for v,(_,ties) in starts[t].items())))
            for v,(pitch,ties) in starts[t].items():
                if 'stop' in ties: assert held[v]==pitch
                held[v]=pitch
            assert None not in held
            frames.append(tuple(held))
        yield tuple(rhythm), tuple(frames)

def snapshots(a):
    time, full = a
    ordered = tuple(tuple(x%12 for x in voices) for voices in full)
    mult = tuple(tuple(sorted(x)) for x in ordered)
    return time, tuple(map(frozenset,mult)), mult, ordered, tuple(tuple(sorted(x)) for x in full), full

def main(path):
    pairs = []
    with ZipFile(path) as z:
        for i in range(1,9):
            pairs.extend(zip(music(z,i,'Bach'),music(z,i,'Revoicings'),strict=True))
    assert len(pairs)==80
    print('Sounding intervals:', sum(len(x[0]) for x,y in pairs))
    assert all(x[0]==y[0] for x,y in pairs)
    assert sum(len(x[0]) for x,y in pairs)==3966
    all_pairs=list(range(1,81))
    for k,name in enumerate(('rhythm','pc set','pc multiset','pc ordered','pitch bag','full')):
        key=lambda x: (x[0],snapshots(x)[k])
        eq=[n for n,(x,y) in enumerate(pairs,1) if key(x)==key(y)]
        counts=Counter(key(x) for pair in pairs for x in pair)
        assert eq==[all_pairs,all_pairs,[80],[],[],[]][k]
        print(name, 'equal pairs',len(eq),eq if 0<len(eq)<10 else '', 'class histogram',dict(Counter(counts.values())))
    for n in (1,80):
        x,y=pairs[n-1]
        for (t,_),a,b in zip(x[0],x[1],y[1]):
            if t==(96 if n==1 else 0):
                print('Pair',n,'time (ticks/24)',t,'pitches',a,b,'pitch classes',tuple(i%12 for i in a),tuple(i%12 for i in b))
    print('PASS. Revoicings compared only within the 160 published passages.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Use Python with assertions enabled.')
    main(argv[1])
