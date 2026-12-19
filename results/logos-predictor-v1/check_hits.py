"""Audit reported positives against pinned input blobs. No scan for new hits."""
import csv
import hashlib
import json
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

here = Path(__file__).resolve().parent
report = json.loads((here/'report.json').read_text())
lock = here.parents[1]/'preregistrations'/'2026-12-18-logos-predictor-v1.0.1'/'Logos_Predictor'/'forecast.json'
assert hashlib.sha256(lock.read_bytes()).hexdigest() == report['lock']
plan = json.loads(lock.read_text())
assert plan['source'] == report['source']
assert len(report['inputs']) == 37
assert set(report['tests']) == set(plan['rules'])
alpha = dict(zip('אבגדהוזחטיכלמנסעפצקרשת',
                 (1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400)))
finals = str.maketrans('ךםןףץ', 'כמנפצ')

def tokens(verse):
    for node in verse.findall('./{*}w'):
        text = ''.join(c for c in ''.join(node.itertext()) if 'א' <= c <= 'ת')
        if text:
            lemma = node.get('lemma', '')
            ids = {int(x) for x in ''.join(c if c.isdigit() else ' ' for c in lemma).split()}
            yield text, sum(alpha[c] for c in text.translate(finals)), ids

def evidence(test, items):
    if test == 'healing':
        return [(i,i,value,'') for i,(_,value,_) in enumerate(items,1) if value in (6,28,496)]
    if test == 'building':
        witnesses = []
        total = 0
        k = 5
        for i, (_,value,_) in enumerate(items[:-1],1):
            total += value
            while k*(k+1)//2 < total:
                k += 2
            if k*(k+1)//2 == total:
                witnesses.append((1,i,total,k))
        return witnesses
    raise ValueError('Unexpected recorded test')

wanted = {}
for test, entry in report['tests'].items():
    assert entry['observed'] == len(set(entry['verses'])) == len(entry['verses'])
    for ref in entry['verses']:
        wanted.setdefault(ref,[]).append(test)
out = csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['test','verse','lemma_words','lemma_ids','first_word','last_word','consonants','score','triangular_index','witnesses_in_verse'])
count = 0
for path, digest in report['inputs'].items():
    raw = subprocess.check_output(['git','--no-replace-objects','-C',sys.argv[1],'show',report['source']+':'+path])
    assert hashlib.sha256(raw).hexdigest() == digest
    for verse in ET.fromstring(raw).iterfind('.//{*}verse'):
        ref = verse.get('osisID')
        if ref not in wanted:
            continue
        items = list(tokens(verse))
        for test in wanted.pop(ref):
            markers = set(plan['rules'][test][0])
            words = [(word,sorted(markers & ids)) for word,_,ids in items if markers & ids]
            hits = evidence(test,items)
            assert hits and words, (ref,test)
            start,end,score,k = hits[0]
            out.writerow([test,ref,' '.join(x for x,_ in words),
                          ' '.join(str(i) for _,group in words for i in group),
                          start,end,' '.join(x for x,_,_ in items[start-1:end]),score,k,len(hits)])
            count += 1
assert not wanted
assert count == sum(t['observed'] for t in report['tests'].values())
print(f'Checked {count} reported verse hits and all 37 input hashes.',file=sys.stderr)
