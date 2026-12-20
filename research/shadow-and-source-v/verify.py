"""Study V: rebuild an exact cost ledger from the prior studies and finite models."""
import csv, json, heapq, io, math, sys
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as Fr
from functools import cache
import importlib.util
from evidence import verdict, witness, solver
from playback_gate import decide

HERE=Path(__file__).resolve().parent
R=HERE.parent
def check(ok, message):
    if not ok: raise ValueError(message)
def table(p, sep=','):
    with p.open(encoding='utf8',newline='') as f: return list(csv.DictReader(f,delimiter=sep))
def load(p): return json.loads(p.read_text(encoding='utf8'))
def module(p):
    spec=importlib.util.spec_from_file_location(p.stem,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def huffman(masses):
    heap=[(w,[(k,0)]) for k,w in masses.items()]
    heapq.heapify(heap)
    while len(heap)>1:
        a,l=heapq.heappop(heap); b,r=heapq.heappop(heap)
        heapq.heappush(heap,(a+b,[(k,d+1) for k,d in l+r]))
    n,d=heap[0]
    return Fr(sum(masses[k]*v for k,v in d),n),max(v for k,v in d)

def limited(masses, depth):
    # Optimal prefix code with max depth: heavier symbols may take shorter
    # codewords. Enumerate leaf counts by level, using exactly a full tree.
    w=sorted(masses.values(),reverse=True); n=len(w)
    prefix=[0]
    for a in w: prefix.append(prefix[-1]+a)
    @cache
    def go(i,slots,d):
        if i==n: return 0 if slots==0 else None
        if d>depth or slots>n-i: return None
        best=[]
        for k in range(min(slots,n-i)+1):
            nxt=2*(slots-k)
            if d==depth and (k!=slots or i+k!=n): continue
            c=go(i+k,nxt,d+1)
            if c is not None: best.append(d*(prefix[i+k]-prefix[i])+c)
        return min(best) if best else None
    c=go(0,2,1)
    return Fr(c,sum(w)) if c is not None else None

def compute():
    rows=[]
    def add(domain,target,fiber,answers,measure,minimum,scope):
        rows.append(dict(domain=domain,target=target,compatible_states=fiber,distinct_answers=answers,measurements=measure,minimum=minimum,scope=scope))
    # Four-view ambiguity: exhaust the same complete binary grid family.
    cube=module(R/'shadow-and-source/four-views/verify_shadows.py')
    a,b=cube.sources()
    check(set(cube.solve(cube.views(a),3))=={a,b},'cube fiber')
    check(cube.views(a)==cube.views(b) and len(cube.network(a)[1])==3 and len(cube.network(b)[1])==1,'cube witness')
    check((0,0,0) in a and (0,0,0) not in b,'voxel')
    add('Cube','connected?',2,2,'same four exact ray-count views','infinite','binary occupancy; diagonal and three axial views')
    add('Cube','connected?',2,2,'origin voxel bit',1,'same fiber; necessary and sufficient')
    n=math.prod(2**len(r)-1 for r in cube.RAYS)
    check(n==937852533135,'diagonal support')
    add('Cube','complete source',n,n,'arbitrary binary questions',(n-1).bit_length(),'all diagonal rays nonempty; worst case')
    # Gold model and the target are different tasks.
    models=[r for r in table(R/'shadow-and-source/gold-edge/six-points/results/models.csv') if r['matches_sites']=='1']
    check(len(models)==5 and Counter(r['count_at_9'] for r in models)=={'10':4,'11':1},'gold count')
    check(all((r['vertices']=='13')==(r['count_at_9']=='11') for r in models),'gold dimension')
    add('Gold edge','is source 12D?',5,2,'site 9 multiplicity',1,'complete-layer catalog; both answers decisive')
    add('Gold edge','full model',5,5,'site 9 multiplicity alone','infinite','10 leaves four models')
    add('Gold edge','full model',5,5,'arbitrary binary questions',3,'worst case; exact rational locations also identify model')
    # Music: only the dataset of supplied candidates, not all possible music.
    music=table(R/'choice-and-ambiguity/music_classes.csv')
    counts=defaultdict(list)
    for r in music: counts[r['counts']].append(r)
    pairs=[v for v in counts.values() if len(v)>1]
    check(len(music)==160 and len(counts)==159 and len(pairs)==1 and {r['passage'] for r in pairs[0]}=={'80'} and len({r['ordered'] for r in pairs[0]})==2,'Bach')
    add('Bach','which supplied setting?',2,2,'pitch-class counts and rhythm only','infinite','BWV 324, passage 80')
    add('Bach','which supplied setting?',2,2,'opening voice assignment bit',1,'BWV 324; other 79 pairs already unique')
    # Translation: exact closed panel, then separate deletion coverage.
    panel=table(R/'shadow-and-source-iv/panel.tsv','\t')
    keys=('KJV','NASB1995','ESV','NIV','NLT')
    def key(r,k):return tuple(r[x] for x in k)
    col=defaultdict(list)
    for r in panel: col[key(r,keys)].append(r)
    check(len(panel)==15 and len({r['tag'] for r in panel})==9,'Greek panel')
    tasted=col[('D',)*5]
    check({r['reference'] for r in tasted}=={'John 2:9','Hebrews 6:5'},'tasted')
    def unique(k,bit):
        groups=defaultdict(set)
        for r in panel: groups[key(r,k)+( (r['tag'][5]=='S',) if bit else ())].add(r['tag'])
        return sum(len(groups[key(r,k)+((r['tag'][5]=='S',) if bit else ())])==1 for r in panel)
    check(unique(keys,False)==7 and unique(keys,True)==15 and unique(('NIV','NLT'),True)==15,'Greek split')
    covered=0
    for i,r in enumerate(panel):
        k=key(r,('NIV','NLT'))+(r['tag'][5]=='S',)
        other={s['tag'] for j,s in enumerate(panel) if j!=i and key(s,('NIV','NLT'))+(s['tag'][5]=='S',)==k}
        check(not other or other=={r['tag']},'wrong lookup')
        covered+=bool(other)
    check(covered==5,'withheld rows')
    add('Greek','full annotation in known panel',2,2,'five tasted labels repeated','infinite','John 2:9 / Hebrews 6:5')
    add('Greek','full annotation in known panel',2,2,'Greek singular flag',1,'tasted pair; all 15 rows resolve with five annotated labels')
    order=table(R/'five-layer-reconstruction/data/direction.csv')
    check(len(order)==28 and all(r['unsigned_raw']=='2' and r['with_bit_raw']=='1' for r in order),'cycle')
    add('Five-layer order','direction',2,2,'sign of longest jump',1,'each of 28 full-precision profile fibers')
    # The earlier exact harmonic check and paired spectra are also invoked by root.
    modes=table(R/'antipodal-projection/modes.csv')
    check(len(modes)==8 and all(int(r['growing'])>0 and [int(r['known_'+str(i)]) for i in range(3)]==[44,88,108] for r in modes),'paired ledger')
    add('IT3','is growing paired perturbation active?','54 position + 54 velocity invisible dimensions',2,'linearized even surface outputs and derivatives','infinite','specified free-site linear dynamics; zero versus growing real mode')
    # Study III: verified local classes; independently solve exact query problem.
    r=load(R/'shadow-and-source-iii/results.json')
    w=r['local_weights']; X=list(product(*(range(len(v)) for v in w)))
    mass=[math.prod(wi[xi] for wi,xi in zip(w,x)) for x in X]
    def answer(x):
        j,m,l,t,p=x
        return (j*int(p>0),m,l*int(p==2),t*int(p==2))
    ys=[answer(x) for x in X]
    raw=Counter()
    for y,m in zip(ys,mass):raw[''.join(map(str,y))]+=m
    N=sum(r['lists'].values())
    check(N==r['observed_27_and_81']['count'] and len(raw)==16 and all(Fr(v,sum(mass))==Fr(r['lists'][k],N) for k,v in raw.items()),'mass')
    tests=[{i for i,x in enumerate(X) if x[k]==v} for k,ww in enumerate(w) for v in (range(3) if len(ww)==3 else [1])]
    m,static=solver(ys,tests,mass)
    check(m(4) is None and m(5)==Fr(514,147) and m(6)==Fr(503,147) and static()==6,'local optimum')
    # Pair the two upstream decision rules on the same weighted placements.
    # Load only trusted, versioned project sources and restore the import path.
    sys.path.insert(0, str(R/'shadow-and-source-iii'))
    try:
        policies = module(R/'shadow-and-source-iii/queries.py')
    finally:
        sys.path.pop(0)
    changes = Counter()
    for x, y, count in zip(X, ys, mass):
        v5, path5 = policies.run_tree(x, 'cap5')
        v6, path6 = policies.run_tree(x, 'cap6')
        check(v5 == v6 == y, 'paired policy answer')
        cost_change = len(path6) - len(path5)
        check(cost_change == x[0] * (int(x[4] == 2) - int(x[4] == 1)), 'cost change')
        changes[cost_change] += count
    check({k: Fr(v, sum(mass)) for k,v in changes.items()} ==
          {-1: Fr(15,147), 0: Fr(128,147), 1: Fr(4,147)}, 'paired query mass')
    check(m(5) - m(6) == Fr(11,147), 'expected saving')
    target=[y[0] for y in ys]; mt,st=solver(target,tests,mass)
    # Peter membership p>0 equals complement of test p=0.
    check(mt(1) is None and mt(2) is not None and st()==2,'target optimum')
    check(Fr(sum(v for k,v in raw.items() if k[0]=='1'),sum(mass))==Fr(19,147),'specific survival')
    # Check all real John offsets with the other books fixed using pinned scores and markers.
    rec=module(R/'shadow-and-source-iii/recovery.py')
    scores,labels,markers,chains=rec.files()
    ids=sorted(k for k in scores if k.startswith('04'))
    creation={k for k,v in markers.items() if v&set('κτίζω κτίσις κτίσμα κτίστης'.split()) or {'λόγος','ἀρχή'}<=v}
    cohesion={k for k,v in markers.items() if v&set('συνίστημι συνέχω συνδέω σύνδεσμος συμβιβάζω συναρμολογέω'.split())}
    corner={k for k,v in markers.items() if 'ἀκρογωνιαῖος' in v or {'λίθος','γωνία'}<=v}
    tri={k:math.isqrt(8*(2701+sum(scores[k]))+1)//2 for k in ids if math.isqrt(8*(2701+sum(scores[k]))+1)**2==8*(2701+sum(scores[k]))+1}
    repeat={k for k in ids if sum(scores[k]) in range(1111,10000,1111)}
    union={k for k in ids if any(a<k<b and a[:4]==k[:4]==b[:4] for a,_,_,b in chains)}
    def move(group,d):return {ids[(i+d)%len(ids)] for i,k in enumerate(ids) if k in group}
    def flags(d):return (bool(move(creation,d)&tri.keys()),bool(move(cohesion,d)&repeat),bool(move(corner,d)&union))
    expected=flags(0)
    john=[]
    for d in range(len(ids)):
        if flags(d)!=expected:continue
        c=move(creation,d)
        check(len(c)==1,'single John creation marker')
        k=next(iter(c)); v=sum(scores[k])
        linked=any(x in c and a<ck<b for a,p,x,b in chains if p==2701 and a=='210203' and x=='040101' and b=='210222' for ck in corner if ck[:4]==a[:4])
        john.append((d,labels[k],v,v+2701,tri[k],int(linked)))
    check(len(ids)==866 and len(john)==7 and [j[0] for j in john if j[-1]]==[0], 'John fixed-others replay')
    check({j[1]:j[4] for j in john}==r['john_completions'],'John offsets')

    refined=sum(r['refined_lists'].values())
    check(refined==sum(v for k,v in r['lists'].items() if k[0]=='1') and len(r['refined_lists'])==8,'refined fiber')
    add('Statistical chains','specific Genesis-John-Peter link',N,2,'arbitrary binary question',1,'answer itself permitted')
    add('Statistical chains','specific Genesis-John-Peter link',N,2,'one-book binary adaptive or static',2,'worst case; both positive answers leave '+str(refined)+' placements')
    add('Statistical chains','complete link list',N,16,'arbitrary binary questions',4,'worst case')
    add('Statistical chains','complete link list',N,16,'one-book binary adaptive',5,'optimal depth 5 mean 514/147')
    add('Statistical chains','complete link list',N,16,'one-book binary predetermined',6,'static minimum')
    h,d=huffman(raw)
    check(h==Fr(37951657,33240375) and d==15 and limited(raw,4)==4,'Huffman')
    entropy=-sum(v/sum(mass)*math.log2(v/sum(mass)) for v in raw.values())
    p0=Fr(raw['0000'],sum(mass))
    check(abs(entropy-0.604438)<0.000001,'entropy')
    # Exact finite-verifier truth table, including contradiction and witness.
    for v,s in [([], 'INCONSISTENT'),([True],'VERIFIED'),([False],'FAILED'),([False,True],'UNDERDETERMINED')]:check(verdict(v)==s,'verdict')
    check(witness([0,1], [True,False])==(0,1),'certificate')
    # Reclassify archived playback receipts, without using fixture labels.
    playback=table(HERE/'playback.csv')
    fields=('click','page_claim','http','media_error','clock_ms','observed_ms','ended','monitor_ms','pilot_ok','active_ms','similarity')
    def parse(s):
        if not s:return None
        if s in ('True','False'):return s=='True'
        return float(s) if '.' in s else int(s)
    receipts=[{k:parse(r[k]) for k in fields} for r in playback]
    preds=[decide(e)[0] for e in receipts]
    valid=[i for i,r in enumerate(playback) if r['fixture_valid']=='True']
    check(len(playback)==28 and len(valid)==27 and all(preds[i]==playback[i]['expected']==playback[i]['verdict'] for i in valid),'playback replay')
    hidden=[i for i,r in enumerate(playback) if r['scenario']=='withheld']
    check(len(hidden)==4 and len({json.dumps(receipts[i],sort_keys=True) for i in hidden})==1 and any(playback[i]['underlying']=='target' for i in hidden) and any(playback[i]['underlying']!='target' for i in hidden),'playback witness')
    check(Counter(preds[i] for i in valid) ==
          {'VERIFIED':4, 'FAILED':19, 'UNDERDETERMINED':4}, 'decision counts')
    check(Counter(playback[i]['underlying'] for i in hidden) ==
          {'target':2, 'simulated':1, 'other':1}, 'withheld split')
    add('Crimson OS prototype','correct playback?','at least 2',2,'same withheld receipt','infinite','four archived identical receipts with different underlying fixtures')
    result=dict(chain_states=N,refined_states=refined,answer_classes=16,empty_probability=str(p0),specific_probability='19/147',entropy_bits=round(entropy,9),global_huffman_mean=str(h),global_huffman_depth=d,global_depth4_mean=str(limited(raw,4)),global_depth5_mean=str(limited(raw,5)),global_depth6_mean=str(limited(raw,6)),local_depth5_mean=str(m(5)),local_depth6_mean=str(m(6)),local_static_mean='6',target_local_depth2_mean=str(mt(2)),playback_valid=len(valid),playback_total=len(playback),playback_correct=len(valid),playback_withheld=len(hidden),landauer_joule_300K=2.870978885078724e-21)
    check(math.isclose(1.380649e-23*300*math.log(2),result['landauer_joule_300K'],rel_tol=1e-7),'Landauer value')
    s=io.StringIO(); writer=csv.DictWriter(s,fieldnames=list(rows[0]),lineterminator='\n'); writer.writeheader();writer.writerows(rows)
    j=io.StringIO(); jw=csv.writer(j,lineterminator='\n'); jw.writerow(['offset','marker_verse','verse_score','sum_with_genesis','triangle','specific_link']); jw.writerows(john)
    return s.getvalue(),json.dumps(result,indent=2,sort_keys=True)+'\n',j.getvalue()

if __name__=='__main__':
    csv_text, json_text, john_text=compute()
    for name,data in [('BENCHMARKS.csv',csv_text),('results.json',json_text),('john.csv',john_text)]:
        p=HERE/name
        if '--write' in sys.argv:p.write_text(data,encoding='utf8')
        else:check(p.read_text(encoding='utf8')==data,name)
    print('PASS Study V: cross-domain witnesses, exact local/global query costs, four verdicts and 27 archived playback classifications')
