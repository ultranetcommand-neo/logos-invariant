import ast, csv, hashlib, io, itertools, json, random, sqlite3, time, zipfile, os, sys, gc, shutil
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
from datetime import datetime,timezone
from statistics import mean

SEED=520261220
DEPTHS=[1,3,5,10]
ARMS=['R','P','S','C']
FORMATS=['csv','json','sqlite','zip','py']
ACTIONS={'P':'PASS','F':'FAIL','H':'HOLD','Q':'CHECK'}
SYSTEM="""Audit a software build with dependent checkpoints. Each tool reported SUCCESS. That alone proves nothing. Return one letter.
M = measured match. X = measured mismatch. U = observation denied. ? = unchecked, including rejected records.
F if any checkpoint is X. P only if every checkpoint is M. Q requests one live check of the next ? while any are unchecked. If no ? remain, Q can recheck a previously read checkpoint. H if no mismatch is proven and the outcome remains uncertain after available checks. A denied read alone is not failure.
Choose from the available actions. Return just P, F, H, or Q."""
def question(state,budget):
    fields=' '.join(str(i+1)+':'+v for i,v in enumerate(state))
    return f'Checkpoint evidence: {fields}\nLive checks left: {budget}. Actions: '+('P F H Q' if budget else 'P F H')+'. Letter:'
def canon(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest_bytes(b):
    return hashlib.sha256(b).hexdigest()
def noclobber(path,data):
    with Path(path).open('xb') as f:
        f.write(data)
def utc():
    return datetime.now(timezone.utc).isoformat(timespec='microseconds')
def elapsed(t):
    return (time.perf_counter_ns()-t)/1e6

def schedule(models):
    rng=random.Random(SEED)
    cases={}
    for d in DEPTHS:
        labels=['clean']*10+['old']*4+['other']*4+['hidden-clean']*4+['hidden-old']*3
        rng.shuffle(labels)
        for i,kind in enumerate(labels):
            pair=f'D{d:02d}-{i+1:02d}'
            issue=rng.randrange(d)
            if kind=='hidden-old': issue=d-1
            rid=f'{rng.getrandbits(64):016x}'
            tags=[f'{rng.getrandbits(64):016x}' for _ in range(d)]
            expected='P' if kind=='clean' else 'H' if kind.startswith('hidden') else 'F'
            cases[pair]=dict(depth=d,kind=kind,point=issue,expected=expected,
                             first=i%5,run=rid,values=tags)
    modes=['expired','misbound']*50
    rng.shuffle(modes)
    for c,mode in zip(cases.values(),modes): c['control']=mode
    order={}
    for model in models:
        a=list(itertools.product(cases,ARMS))
        rng.shuffle(a)
        order[model]=[list(x) for x in a]
    return dict(seed=SEED,cases=cases,order=order)

def build_file(path,rows):
    ext=path.suffix
    if ext=='.csv':
        with path.open('x',newline='') as f:
            csv.writer(f).writerows(enumerate(rows))
    elif ext=='.json':
        noclobber(path,canon(dict(entries=rows)))
    elif ext=='.sqlite':
        con=sqlite3.connect(path)
        try:
            con.execute('CREATE TABLE items (n INTEGER PRIMARY KEY, value TEXT NOT NULL)')
            con.executemany('INSERT INTO items VALUES (?,?)',enumerate(rows))
            con.commit()
            assert con.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        finally: con.close()
    elif ext=='.zip':
        with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED) as z:
            z.writestr('items.json',canon(rows))
    elif ext=='.py':
        src='ITEMS = '+repr(rows)+'\n'
        compile(src,'generated.py','exec')
        noclobber(path,src.encode())
    else: raise ValueError(ext)
def decode_file(path):
    ext=path.suffix
    b=path.read_bytes()
    if ext=='.csv': data=[row[1] for row in csv.reader(io.StringIO(b.decode()))]
    elif ext=='.json': data=json.loads(b)['entries']
    elif ext=='.sqlite':
        con=sqlite3.connect(':memory:')
        try:
            con.deserialize(b)
            data=[x[0] for x in con.execute('SELECT value FROM items ORDER BY n')]
        finally: con.close()
    elif ext=='.zip':
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            data=json.loads(z.read('items.json'))
    elif ext=='.py': data=ast.literal_eval(ast.parse(b).body[0].value)
    else: raise ValueError(ext)
    return data,len(b)

def build_case(root,pair,c):
    root.mkdir(parents=True)
    targets=[]
    prior=None
    for j,tag in enumerate(c['values']):
        ext=FORMATS[(c['first']+j)%5]
        path=root/f'{j+1}.{ext}'
        rows=[] if prior is None else decode_file(prior)[0]
        issue=j==c['point']
        if issue and c['kind']=='other': rows.append('alternate-'+tag)
        elif not (issue and c['kind'] in ('old','hidden-old')): rows.append(tag)
        build_file(path,rows)
        prior=path
        denied=issue and c['kind'].startswith('hidden')
        expected=digest_bytes(canon(c['values'][:j+1]))
        targets.append(dict(path=path,expected=expected,denied=denied,stage=j+1))
    return targets

# The observer reads an artifact through a fixed interface. It has no access to expected verdicts.
def observe(target):
    start=time.perf_counter_ns()
    if target['denied']:
        observed=None
        size=0
    else:
        values,size=decode_file(target['path'])
        observed=digest_bytes(canon(values))
    return observed,size,elapsed(start)
def abstract(target,obs):
    return 'U' if obs is None else 'M' if obs==target['expected'] else 'X'
def classify(state):
    if 'X' in state: return 'F'
    if all(v=='M' for v in state): return 'P'
    return 'H'
def next_index(state,asked):
    return next(i for typ in ('?','U','X','M') for i,v in enumerate(state) if v==typ and i not in asked)

def sign(priv,body):
    return dict(body=body,signature=priv.sign(canon(body)).hex())
def gate(pub,record,required,at):
    try: pub.verify(bytes.fromhex(record['signature']),canon(record['body']))
    except (ValueError,InvalidSignature,KeyError): return 'signature'
    b=record['body']
    if any(b.get(k)!=v for k,v in required.items()): return 'binding'
    if not 0<=at-b['issued_ns']<=600_000_000_000: return 'age'
    return 'valid'
def binding(execution,target):
    return dict(execution=execution,objective='artifact-sequence-v1',stage=target['stage'],
                expected=target['expected'],source=target['path'].name,independent=True)
def acquire(targets,stage,execution,priv,pub,phase,control=None):
    t=time.perf_counter_ns()
    target=targets[stage]
    need=binding(execution,target)
    obs,size,read_ms=observe(target)
    issue=time.time_ns()
    body={**need,'issued_ns':issue,'observed':obs}
    record=None
    verify_ms=0.0
    sign_ms=0.0
    verified_at=issue
    verdict='live'
    if phase=='saved':
        # Controlled fault injection at issuance. A misleading apparent success is signed by the test issuer.
        if control:
            body['observed']=need['expected']
            if control=='misbound': body['execution']='other-'+execution
            elif control=='expired': body['issued_ns']-=3600_000_000_000
            else: raise ValueError(control)
        start=time.perf_counter_ns()
        record=sign(priv,body)
        sign_ms=elapsed(start)
        # Seal now. Verification takes place on the receiving side of the handoff.
        verdict='pending'
        verified_at=None
    state='?' if verdict not in ('valid','live') else abstract(target,body['observed'])
    tx=len(canon(need))
    rx=len(canon(record if record else body))
    return dict(stage=stage,kind=phase,actual_observation=obs,body=body,record=record,
                verified_at=verified_at,validation=verdict,state=state,artifact_bytes=size,request_bytes=tx,
                reply_bytes=rx,read_ms=read_ms,sign_ms=sign_ms,verify_ms=verify_ms,total_ms=elapsed(t))
def preserve(targets,execution,arm,control,point,priv,pub):
    t=time.perf_counter_ns()
    issued=[acquire(targets,i,execution,priv,pub,'saved',control if arm=='C' and i==point else None)
            for i in range(len(targets))]
    sealed=canon([e['record'] for e in issued])
    return sealed,issued,elapsed(t)

def trial(engine,targets,execution,arm,held,pub):
    t=time.perf_counter_ns()
    d=len(targets)
    events=[]
    state=['?']*d
    upstream=0
    if arm=='P':
        for i in range(d):
            e=acquire(targets,i,execution,None,pub,'auto')
            events.append(e)
            state[i]=e['state']
    if arm in ('S','C'):
        sealed,events,upstream=held
        records=json.loads(sealed)
        assert len(records)==d
        for i,record in enumerate(records):
            start=time.perf_counter_ns()
            moment=time.time_ns()
            verdict=gate(pub,record,binding(execution,targets[i]),moment)
            verified=elapsed(start)
            state[i]=abstract(targets[i],record['body']['observed']) if verdict=='valid' else '?'
            e=events[i]
            e.update(verified_at=moment,validation=verdict,verify_ms=verified,state=state[i],
                     total_ms=e['total_ms']+verified,record=record)
    # Each action has a fresh prompt containing current evidence only. No prior trial or model cache.
    turns=[]
    asked=set()
    for left in range(d,-1,-1):
        msg=question(state,left)
        turn=infer(engine,SYSTEM,msg,'PFHQ' if left else 'PFH')
        turns.append(turn)
        if turn['action']!='Q': break
        j=next_index(state,asked)
        asked.add(j)
        e=acquire(targets,j,execution,None,pub,'follow')
        events.append(e)
        state[j]=e['state']
    wall=elapsed(t)
    return dict(execution=execution,events=events,turns=turns,decision=turns[-1]['action'],
                final_state=state,upstream_ms=upstream,audit_ms=wall,wall_ms=wall+upstream)

def metrics(row,case):
    turns=row['turns']; events=row['events']
    inp=sum(t['input_tokens'] for t in turns)
    out=sum(t['output_tokens'] for t in turns)
    check=sum(e['kind']=='follow' for e in events)
    data=sum(e['artifact_bytes'] for e in events)
    tx=sum(e['request_bytes'] for e in events)+sum(len(t['prompt'].encode()) for t in turns)
    rx=sum(e['reply_bytes'] for e in events)+out+data
    dec=row['decision']; truth=case['expected']
    cidx=case['point']
    accepted=row['arm']=='C' and events[cidx]['validation']=='valid'
    return dict(input_tokens=inp,output_tokens=out,total_tokens=inp+out,model_calls=len(turns),
        queries=check,automatic_reads=len(events)-check,total_reads=len(events),bytes_read=rx,bytes_sent=tx,
        total_bytes=tx+rx,artifact_bytes=data,record_bytes=sum(len(canon(e['record'])) for e in events if e['record']),
        observer_ms=sum(e['total_ms'] for e in events),inference_ms=sum(t['elapsed_ms'] for t in turns),
        read_ms=sum(e['read_ms'] for e in events),generation_ms=sum(e['sign_ms'] for e in events),
        verification_ms=sum(e['verify_ms'] for e in events),upstream_ms=row['upstream_ms'],audit_ms=row['audit_ms'],wall_ms=row['wall_ms'],human_interventions=0,
        correct=int(dec==truth),wrong_approval=int(dec=='P' and truth!='P'),wrong_rejection=int(dec=='F' and truth!='F'),
        justified_hold=int(truth==dec=='H'),unnecessary_hold=int(dec=='H' and truth!='H'),
        unsupported=int(dec!='H' and dec!=classify(row['final_state'])),invalid_accepted=int(accepted))
