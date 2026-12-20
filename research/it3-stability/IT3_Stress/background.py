"""Evaluate the axial sum for every earlier physical force vector.
Use prior primary-radius units. Only signs are compared across unit systems."""
from modes import *
import hashlib
from pathlib import Path
assert hashlib.sha256(Path('prior_sites.csv').read_bytes()).hexdigest()=='7c41a320c8ab49a06ae56a1e5e171b5b54f53883b968d39e0bd6316fa4f7e06b'
rows=list(csv.DictReader(open('prior_sites.csv')))
for case in sorted(set(row['case'] for row in rows)):
    data=[row for row in rows if row['case']==case and row['axis']=='001']
    assert [int(row['id']) for row in data]==list(range(36))
    acc=np.array([[float(row['a'+s]) for s in 'xyz'] for row in data])
    for sl,name in [(slice(0,12),'P'),(slice(12,None),'S')]:
        B=-(SITES[sl]/RP).T@acc[sl]
        d=np.linalg.eigvalsh((B+B.T)/2)
        assert d[0]>0 and d[-1]-d[0]<1e-8
        print(case,name,'axial lower bound in primary units',d[0])
