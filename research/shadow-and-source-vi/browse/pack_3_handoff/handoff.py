def design3(models):
    seed=7162026
    rng=random.Random(seed)
    cases={}
    for d in DEPTHS:
        labels=['clean']*10+['old']*4+['other']*4+['hidden-clean']*4+['hidden-old']*3
        rng.shuffle(labels)
        for i,kind in enumerate(labels):
            name=f'H{d:02d}-{i+1:02d}'
            point=d-1 if kind=='hidden-old' else rng.randrange(d)
            keep=rng.randrange(d)
            cases[name]=dict(depth=d,kind=kind,point=point,keep=keep,first=rng.randrange(5),
                run=f'{rng.getrandbits(64):016x}',values=[f'{rng.getrandbits(64):016x}' for j in range(d)],
                expected=('P' if kind=='clean' else 'H' if kind.startswith('hidden') else 'F'))
    out={}
    for rid in models:
        assignments=[[n,a] for n in cases for a in 'PLSE']
        rng.shuffle(assignments)
        out[rid]=assignments
    return dict(seed=seed,cases=cases,order=out)

def fixture3(base,plan):
    return fixtures1(base,plan)

def confirm3(decision,state):
    if decision=='P' and state and all(v=='M' for v in state): return 'P'
    if decision=='F' and 'X' in state: return 'F'
    return 'H'

def block3(engine,bank,plan,key,pub):
    for pair,arm in plan['order'][engine.rid]:
        case=plan['cases'][pair]
        targets=bank[pair]
        execution=case['run']+arm
        events=[]
        upstream=0
        at=None
        if arm in 'SE':
            sealed,events,upstream=preserve(targets,execution,'S',None,None,key,pub)
        start=time.perf_counter_ns()
        state=['?']*len(targets)
        if arm in 'SE':
            records=json.loads(sealed)
            at=max(rec['body']['issued_ns'] for rec in records)+(1_000_000_000 if arm=='S' else 600_000_000_001)
            for i,(t,rec,e) in enumerate(zip(targets,records,events)):
                tick=time.perf_counter_ns()
                mark=gate(pub,rec,binding(execution,t),at)
                cost=elapsed(tick)
                if mark=='valid': state[i]=abstract(t,rec['body']['observed'])
                e.update(verified_at=at,validation=mark,verify_ms=cost,state=state[i],
                         total_ms=e['total_ms']+cost,record=rec)
        for i,t in enumerate(targets):
            if state[i]!='?': continue
            target=dict(t,denied=t['denied'] or (arm!='P' and i>=case['keep']))
            e=acquire([target if j==i else u for j,u in enumerate(targets)],i,execution,None,pub,'auto')
            events.append(e)
            state[i]=e['state']
        intake=elapsed(start)
        tick=time.perf_counter_ns()
        reference=classify(state)
        direct_ms=elapsed(tick)
        msg=question(state,0)
        turn=infer(engine,SYSTEM,msg,'PFH')
        raw=turn['action']
        tick=time.perf_counter_ns()
        guarded=confirm3(raw,state)
        guard_ms=elapsed(tick)
        wall=elapsed(start)
        yield dict(pair=pair,arm=arm,execution=execution,events=events,turns=[turn],decision=raw,
                   final_state=state,upstream_ms=upstream,audit_ms=wall,wall_ms=wall+upstream,
                   intake_ms=intake,logical_at_ns=at,reference=reference,direct_ms=direct_ms,
                   guarded=guarded,guard_ms=guard_ms)
