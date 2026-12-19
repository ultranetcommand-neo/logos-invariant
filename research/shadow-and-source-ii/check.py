"""Offline comparison of two-score verse pairs. Python 3.10+ standard library."""
import argparse
import csv
import gzip
import hashlib
from collections import Counter, defaultdict
from itertools import accumulate
from math import comb, isqrt
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parent
TASTE = 'γεύομαι'
# Labels for the four reported rare hits. All V- tags enter the search.
LABELS = (TASTE, 'κατάγω', 'ἐνδυναμόω', 'κατέρχομαι')
JOHN = '040101'
VAL = dict(zip('αβγδεϛζηθικλμνξοπϟρστυφχψωϡ', [*range(1,10),*range(10,100,10),*range(100,1000,100)]))
VAL['ς'] = 200

def score(word):
    norm = unicodedata.normalize('NFD',word).lower()
    ordinary = sum(VAL[c] for c in norm if c.isalpha())
    return (ordinary + 10*norm.count('\u0345'), ordinary)

def rebuild(folder):
    # Store only scores, verb IDs and the 15 forms under study.
    ids = {lemma:i for i,lemma in enumerate(LABELS,1)}
    verses = {}
    with (ROOT/'source_hashes.csv').open(encoding='utf8') as manifest:
        for book in csv.DictReader(manifest):
            name = book['file']
            raw = (folder/name).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=book['sha256']:
                raise ValueError('Unexpected file: '+name)
            for line in raw.decode().splitlines():
                k,pos,_,_,word,_,lemma = line.split()
                verb = ids.setdefault(lemma,len(ids)+1) if pos=='V-' else 0
                verses.setdefault(k,(name.split('-')[1],[]))[1].append((*score(word),verb,word if lemma==TASTE else ''))
    return verses

def pack(verses):
    return ''.join(f'{k} {book} '+ ' '.join(','.join(map(str,row)) for row in words)+'\n'
                   for k,(book,words) in verses.items()).encode()

def unpack(data):
    verses = {}
    for line in data.decode().splitlines():
        k,book,*tokens = line.split()
        words = []
        for token in tokens:
            a,b,v,t = token.split(',')
            words.append((int(a),int(b),int(v),t))
        verses[k]=(book,words)
    return verses

def triangular(n):
    return isqrt(8*n+1)**2==8*n+1

def scan(allrows):
    verses={k:w for k,(_,w) in allrows.items()}
    def ref(k):
        return f'{allrows[k][0]} {int(k[2:4])}:{int(k[4:])}'
    freq = Counter(v for words in verses.values() for a,b,v,t in words if v)
    rare = {v for v,n in freq.items() if n<=freq[1]}
    def verbs(words):
        return {v for a,b,v,t in words if v}
    by_score=defaultdict(list)
    chapters=defaultdict(list)
    earlier={}
    prefix={}
    totals={}
    concordance=[['verse','word_position','form','verse_word_count','counted_total','omitted_total']]
    for k,words in verses.items():
        prefix[k]=list(zip(accumulate(r[0] for r in words),accumulate(r[1] for r in words)))
        totals[k]=prefix[k].pop()
        by_score[totals[k]].append(k)
        chapters[k[:4]].append(k)
        for i,(_,_,v,t) in enumerate(words,1):
            if v==1:
                concordance.append([ref(k),i,t,len(words),*totals[k]])
    for chapter in chapters.values():
        seen=set()
        for k in sorted(chapter):
            earlier[k]=seen.copy()
            seen.update(prefix[k])
    n=len(verses)
    m=sum(1 in verbs(w) for w in verses.values())
    lines=[f'Verses {n}, chapters {len(chapters)}, words {sum(map(len,verses.values()))}',
           f'Taste tokens {freq[1]}, verses {m}, books {len({key[:2] for key,w in verses.items() if 1 in verbs(w)})}',
           f'Unordered verse pairs sharing taste, verb specified in advance: {comb(m,2)} / {comb(n,2)}',
           f'Given one verse with taste, another distinct verse also has it: {m-1} / {n-1}']
    def measure(shared):
        return (1, int(bool(shared)),int(bool(shared&rare)),int(1 in shared))
    # Reference pairs have the same section lengths as 1 Peter 2:3 and Matthew 27:34.
    groups=defaultdict(Counter)
    def add(label,shared,weight=1):
        for i,num in enumerate(measure(shared)):
            groups[label][i]+=num*weight
    twelves=[(k,verbs(w)) for k,w in verses.items() if len(w)==12]
    for k,w in verses.items():
        if len(w)<=4:
            continue
        p=verbs(w[:4])
        for other,z in twelves:
            if k[:2]!=other[:2]:
                add('4-word opening vs 12-word verse, different books',p&z)
    john=[['opening','word_count','later_verse','other_candidate','opening_counted','opening_omitted','later_counted','later_omitted','both_triangular_counted','shared_verb_token_frequencies','includes_taste']]
    pooled = defaultdict(set)
    rare_rows=[['opening','word_count','later_verse','other_candidate','anchor_count','John_anchor','both_triangular_counted','shared_rare_verb_token_frequencies','includes_taste','shared_rare_verbs']]
    # A case counts once even if several anchor verses have the same two totals.
    for v,(x,y) in totals.items():
        collision=by_score[(x,y)]
        if len(collision)!=2:
            continue
        w=next(k for k in collision if k!=v)
        w_verbs=verbs(verses[w])
        for p in chapters[v[:4]]:
            if p>=v: continue
            for j,(a,b) in enumerate(prefix[p],1):
                anchors=by_score.get((x-a,y-b))
                if not anchors or (a,b) in earlier[w]: continue
                shared=verbs(verses[p][:j])&w_verbs
                flags = (triangular(a) and triangular(x), JOHN in anchors)
                pooled[v,w].update(shared)
                add('All eligible numerical cases',shared)
                add('Eligible cases, counted per anchor',shared,len(anchors))
                if w[:2]!=p[:2]:add('Different books only',shared)
                if j==4:add('Opening length 4',shared)
                if j==4 and len(verses[w])==12: add('Opening length 4, other length 12',shared)
                if flags[0]:add('Two counted triangles',shared)
                if flags[1]:
                    add('John 1:1',shared)
                    john.append([ref(p),j,ref(v),ref(w),a,b,x,y,int(flags[0]),' '.join(map(str,sorted(freq[z] for z in shared))),int(1 in shared)])
                if all(flags):add('John 1:1 and two counted triangles',shared)
                if shared & rare:
                    rare_rows.append([ref(p),j,ref(v),ref(w),len(anchors),int(flags[1]),int(flags[0]),' '.join(map(str,sorted(freq[z] for z in shared&rare))),int(1 in shared),
                                      ' '.join(LABELS[z-1] if z<=len(LABELS) else str(z) for z in sorted(shared&rare))])
    for shared in pooled.values():
        add('Distinct ordered candidate pairs, any eligible opening',shared)
    table=[['comparison','eligible','share_any_verb','share_verb_at_most_15_tokens','share_taste']]
    for label,c in groups.items():
        table.append([label,*[c[i] for i in range(4)]])
    return lines,{'concordance.csv':concordance,'comparisons.csv':table,'john_cases.csv':john,'rare_matches.csv':rare_rows}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,help='Verify the bundled data against a pinned MorphGNT directory')
    parser.add_argument('--out',type=Path,help='Write CSV results to this directory')
    args=parser.parse_args()
    data=gzip.decompress((ROOT/'scores_verbs.txt.gz').read_bytes())
    if args.source and pack(rebuild(args.source))!=data:
        raise ValueError('Extract differs from original books')
    lines,tables=scan(unpack(data))
    print(*lines,sep='\n')
    for row in tables['comparisons.csv']:print(*row,sep=' | ')
    for name,rows in tables.items():
        if args.out:
            args.out.mkdir(parents=True,exist_ok=True)
            with (args.out/name).open('w',encoding='utf8',newline='') as f:
                csv.writer(f,lineterminator='\n').writerows(rows)
        else:
            with (ROOT/name).open(encoding='utf8',newline='') as f:
                if list(csv.reader(f))!=[list(map(str,r)) for r in rows]:
                    raise ValueError('Reference mismatch: '+name)
    if not args.out:print('PASS. All reference tables reproduced.')
