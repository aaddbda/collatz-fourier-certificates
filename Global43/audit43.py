from core import *
from certify import kernel
from math import isqrt
from pathlib import Path
import struct,sys
def audit():
 r=ledger()
 check(r)
 assert read('rebuilt.tsv')[0]==read('special.tsv')[0]
 for k,t in ((13,1),(13,22),(12,22)):
  x=ledger(k,t)
  assert set(x)==set(r)
  for g in x:
   for (y,a),(z,b) in zip(x[g],r[g]):
    assert y==z and len(a)==k+1 and all(b[i]==v for i,v in a.items())
 for a in read('kernels.tsv'):
  d,n=kernel(a);m=int(a['m'])
  assert cost(r,(d,n))>=cost(r,full())
  assert all(fee(x,(d,n))>=fee(x,full()) for x in r.values())
 for s in read('scope.tsv'):
  rows=[z for z in read('lags.tsv') if z['scope']==s['scope']]
  for part in [rows[:40],rows[40:]]:
   assert sum(Q(t['lo']) for t in part)<=Q(s['off_hi']) and sum(Q(t['hi']) for t in part)>=Q(s['off_lo'])
 # Exact Fejer coefficient check from all ordered differences of the support.
 for t in range(1,41):
  if not t%3:continue
  for m in range(1,41):
   a=Counter(idx(t*(i-j)) for i in range(m+1) for j in range(m+1))
   assert weighted(m,t)==({k:v*81 for k,v in a.items()},(m+1)**2)
 print('PASS 20 full ledgers, 3 partial ledgers, 54 cosine polynomials, 1080 Fejer kernels')
def match():
 people={(int(r['x']),int(r['t'])):r for r in read('ref/audit_rows.tsv')}
 assert len(people)==20
 steps=[(12,22),(13,1),(13,22)]
 fps=[open('work/k%d_%d/result.bin'%(n,t),'rb') for n,t in steps]
 with open('work/k40_1/result.bin','rb') as f:
  for line in open('input/groups.tsv'):
   x=int(line.split()[0]);z=f.read(730*16)
   assert all(fp.read(730*16)==z for fp in fps)
   for i in range(729):
    a=f.read(41*32)
    if (x,i) in people:
     r=people.pop((x,i));v=[int.from_bytes(a[m:m+32],'little') for m in range(0,len(a),32)]
     assert v[0]==int(r['E2']) and sum(v[3::3])==int(r['s27']) and sum(v[1:])==int(r['s27'])+int(r['s81'])
    p=fps[0].read(13*32);q=fps[1].read(14*32);u=fps[2].read(14*32)
    assert len(a)==1312 and q==a[:448] and p==u[:416]
    assert u==b''.join(a[j*32:(j+1)*32] for j in [idx(22*k) for k in range(14)])
  assert not people and not f.read(1) and all(not p.read(1) for p in fps)
 print('PASS all 488430 points, three independently generated partial streams and 20 prior DP records')
if __name__=='__main__':
 audit()
 if len(sys.argv)>1:match()
