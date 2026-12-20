"""Independent collection from first-block correlations and second-block amplitudes."""
from pathlib import Path
from math import isqrt
import csv,struct,sys
from collections import defaultdict,Counter
if not __debug__:raise RuntimeError
def read(name):
 with open(name) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(name,rows):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
  w.writeheader();w.writerows(rows)
def collect(p):
 assert p in (81,243)
 fields=['zero','s27','s81'] if p==81 else ['zero','s27','s81','s243','odd0','odd']
 hits={int(r['x']):r for r in read('hits18.tsv') if '_' in r['panel']}
 groups=defaultdict(Counter)
 with open('result.bin','rb') as f:
  for line in open('groups.tsv'):
   x,c,i=map(int,line.split());r=hits.pop(x)
   assert x==c+3**69*i and i==int(r['i'])
   a,b=struct.unpack('<qq',f.read(16));z=isqrt(a*a+b*b)
   l=max(z-450,int(r['f2_lo']))*int(r['f3_lo'])<<43
   u=min(z+451,int(r['f2_hi']))*int(r['f3_hi'])<<43
   w=1<<((u-1).bit_length()-3);end=(1+(u-1)//w)*w
   assert end-w<l<=u<=end and end%2**80==0
   t=groups[int(r['j']),end//2**80];t['classes']+=1
   for a,b in struct.iter_unpack('<qq',f.read(729*16)):
    z=isqrt(a*a+b*b)
    y=[int.from_bytes(f.read(32),'little') for _ in fields]
    if p==243:assert y[4]+2*y[5]<=y[0]+2*sum(y[1:4])
    for suffix,F in (('lo',max(0,z-450)**4),('hi',(z+451)**4)):
     t['Y_'+suffix]+=F
     for k,s in zip(fields,y):t[k+'_'+suffix]+=F*s
  assert not hits and not f.read(1) and len(groups)==20
 save('moments.tsv',[dict(j=j,right=d,**g) for (j,d),g in sorted(groups.items())])
if __name__=='__main__':collect(int(sys.argv[1]))
