# One action per condition. No inference cache or model-driven data selection.
def design2(models):
    samples={}
    for d in range(1,11):
        for kind in ('M','U','X'):
            for position in (range(d) if kind!='M' else [-1]):
                state=['M']*d
                if position!=-1: state[position]=kind
                sid=f'{d:02d}_{kind}_{position+1:02d}'
                samples[sid]=dict(depth=d,kind=kind,point=position,states=state,
                                  expected={'M':'P','U':'H','X':'F'}[kind])
    assert len(samples)==120
    rng=random.Random(6212026)
    orders={}
    for rid in models:
        seq=[[sid,a] for sid in samples for a in ['L0','LQ','T0','TQ']]
        rng.shuffle(seq)
        orders[rid]=seq
    return dict(seed=6212026,cases=samples,order=orders)
def query2(values,arm):
    budget=0 if arm[-1]=='0' else len(values)
    msg=question(values,budget)
    if arm[0]=='T':
        # No ground-truth label, only a faithful count of each already visible status.
        census='Totals: '+', '.join(f'{v}={values.count(v)}' for v in ['M','X','U','?'])+'.'
        msg=msg.replace('\nLive checks left:', '\n'+census+'\nLive checks left:')
    return msg,('PFHQ' if budget else 'PFH')
def fixture2(base,plan):
    for c in plan['cases'].values():
        assert classify(c['states'])==c['expected']
    return {sid:c['states'] for sid,c in plan['cases'].items()}
def block2(engine,bank,plan,key,pub):
    for pair,arm in plan['order'][engine.rid]:
        msg,choices=query2(bank[pair],arm)
        turn=infer(engine,SYSTEM,msg,choices)
        yield dict(pair=pair,arm=arm,turns=[turn],decision=turn['action'])
