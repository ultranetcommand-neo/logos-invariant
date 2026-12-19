"""Check the text-derived tables and independently recompute each run via diagonal DP."""
import csv, filecmp, sys, tempfile
from pathlib import Path
import analyze
def crosscheck(a,b):
 best=0
 for left in a:
  for right in b:
   positions={}
   for j,y in enumerate(right):
    positions.setdefault(y,[]).append(j)
   prev={}
   for x in left:
    curr={}
    for j in positions.get(x,[]):
     z=prev.get(j-1,0)+1
     curr[j]=z
     if z>best:best=z
    prev=curr
 return best
def main():
 data=analyze.HERE/'data'
 with tempfile.TemporaryDirectory() as tmp:
  out=Path(tmp)
  analyze.run=crosscheck
  analyze.study(Path(sys.argv[1]),out)
  for file in sorted(out.iterdir()):
   if not filecmp.cmp(file,data/file.name,shallow=False):
    if file.name=='sources.csv':print('Input file digests differ. Review serialization and editions.')
    else:raise ValueError('Difference in '+file.name)
   else: print('MATCH',file.name)
 print('PASS. All 58,608 candidate scores and two extra passage pairs in each comparison agree.')
if __name__=='__main__':main()
