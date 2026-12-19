"""Offline verification. Uses only the standard library and the score ledgers."""
import csv,json,hashlib,sys
from pathlib import Path
from collections import Counter,defaultdict
from analyze import channels,versions,table,unique,expand,collapse
base=Path(__file__).resolve().parent
def load(x):return list(csv.DictReader((base/'data'/f'{x}.csv').open(encoding='utf8')))
def compute():
 index=list(csv.DictReader((base/'index.tsv').open(encoding='utf8'),delimiter='\t'))
 scores=load('scores')
 pairs=[(r['ot'],r['nt']) for r in index]
 secondary={(o,n) for o,n,kind in csv.reader((base/'second_index.tsv').open(),delimiter='\t') if kind=='quotation'}
 for r in index:
  assert any((o,n) in secondary for o in collapse(expand(r['ot'])) for n in collapse(expand(r['nt'])))==bool(int(r['marlowe_primary_overlap']))
 assert [(r['ot'],r['nt']) for r in scores]==pairs and len(pairs)==len(set(pairs))==124
 matrix=load('candidates')
 lookup={(r['ot'],r['nt']):r for r in matrix}
 assert [lookup[p] for p in pairs]==scores
 ot=unique(o for o,n in pairs);nt=unique(n for o,n in pairs)
 assert len(lookup)==len(matrix)==len(ot)*len(nt)==88*111
 pset=set(pairs)
 withheld=[r for p,r in lookup.items() if p not in pset]
 def hit(r,k,t):return int(r[k])>=t
 matched=[r for i,r in enumerate(scores) if index[i]['marlowe_primary_overlap']=='1']
 out={'pairs':len(pset),'ot':len(ot),'nt':len(nt),'not_listed':len(withheld),'overlap':len(matched)}
 rows=[]; recovery=[]
 for threshold in [3,4,5,6]:
  for k in channels:
   gg=[x for x in scores if hit(x,'Greek',threshold)]
   both=sum(hit(x,k,threshold) for x in gg)
   hits=sum(hit(x,k,threshold) for x in scores)
   by_nt=Counter()
   for n in nt:
    winner=max(int(lookup[o,n][k]) for o in ot)
    top=[o for o in ot if int(lookup[o,n][k])==winner]
    outcome='below' if winner<threshold else 'tie' if len(top)>1 else 'listed' if (top[0],n) in pset else 'unlisted'
    by_nt[outcome]+=1
    if threshold==4:recovery.append(dict(nt=n,edition=k,words=winner,result=outcome,best=' | '.join(top) if winner>=4 else ''))
   rows.append(dict(min_words=threshold,edition=k,linked=hits,greek=len(gg),both=both,greek_only=len(gg)-both,version_only=hits-both,neither=len(scores)-len(gg)-hits+both,other_pairs=sum(hit(x,k,threshold) for x in withheld),second_index=sum(hit(x,k,threshold) for x in matched),unique_listed=by_nt['listed'],unique_unlisted=by_nt['unlisted'],tied=by_nt['tie'],below=by_nt['below']))
   assert sum(by_nt.values())==111
 out['thresholds']=rows
 out['same_source']={}
 for width in (3,4,5,6):
  for label,ks in [('all',channels),('english',versions)]:
   ok=[]
   for n in nt:
    found=[]
    for k in ks:
     vals=[int(lookup[o,n][k]) for o in ot];m=max(vals)
     if m>=width and vals.count(m)==1:
      o=ot[vals.index(m)]
      if (o,n) in pset:found.append(o)
    if len(found)==len(ks) and len(set(found))==1:ok.append({'nt':n,'ot':found[0]})
   out['same_source'][label+str(width)]=len(ok)
   if label=='all' and width==4:stable=ok
 out['across_english']=dict(sorted(Counter(sum(hit(r,k,4) for k in versions) for r in scores).items()))
 out['greek_and_all']=sum(all(hit(r,k,4) for k in channels) for r in scores)
 out['acrostic']={k:sum(len(set(r[k]))==1 for r in load('acrostic')) for k in ['Hebrew']+channels}
 assert len(load('acrostic'))==22 and all(len(x[k])==8 for x in load('acrostic') for k in ['Hebrew']+channels)
 out['taste']={k:dict(Counter(r[k] for r in load('taste'))) for k in versions}
 assert all(sum(v.values())==15 for v in out['taste'].values())
 a=load('alignment')
 only=set(y for x in ot for y in collapse(expand(x)))
 a=[r for r in a if r['english_reference'] in only]
 assert len(a)==len(only)
 y=[r for r in a if int(r['yhwh'])]
 out['ot_verses']=len(a)
 out['yhwh_verses']=len(y)
 out['lord_in_those']={k:sum(int(x[k])>0 for x in y) for k in ['kyrios']+[k+'_lord' for k in versions]}
 out['nt_verses']=len(set(y for x in nt for y in collapse(expand(x))))
 out['words_in_ot']={k:sum(int(r[k]) for r in a) for k in ['hebrew_tokens','greek_tokens']}
 return json.loads(json.dumps(out)),recovery,stable
if __name__=='__main__':
 out,recovery,stable=compute()
 if '--write' in sys.argv:
  (base/'summary.json').write_text(json.dumps(out,indent=2)+'\n')
  table(base/'data'/'thresholds.csv',out['thresholds'])
  table(base/'data'/'retrieval.csv',recovery)
  table(base/'data'/'stable.csv',stable)
 else:
  assert out==json.loads((base/'summary.json').read_text())
  assert all(load(name)==[{k:str(v) for k,v in row.items()} for row in rows] for name,rows in [('thresholds',out['thresholds']),('retrieval',recovery),('stable',stable)])
  print('PASS: score tables, threshold sweep, retrieval, letter blocks, lexical counts and summary agree.')
 for r in out['thresholds']:
  if r['min_words']==4:print(r)
 print({k:v for k,v in out.items() if k not in ['thresholds']})
