"""Bill only on the requested progression and optionally one independent peak."""
from certify import *
def bill(n,t,split):
 rs=ledger(n,t)
 poly=kernel(next(r for r in read('kernels.tsv') if int(r['m'])==n and int(r['step'])==t))
 total=cost(rs,poly)
 add=0
 if split:
  r=read('rebuilt.tsv')[0];assert int(r['v'])==239
  peakrow=[(F**4,{k:int(r['a%d'%k])*F**4 for k in range(41)}) for F in [max(0,int(r['z'])-450),int(r['z'])+451]]
  add=cost({G:peakrow},full())
  rs[G]=without(rs[G],peakrow)
  assert min(rs[G][0][1].values())>=0
 # Agreement of group totals with independent full data is checked separately.
 rem=cost(rs,poly)
 return dict(n=n,step=t,split=int(split),simple=fmt(cost(rs,weighted(n,t))+add),without_split=fmt(total),remaining=fmt(rem),peak=fmt(add),upper=fmt(rem+add),passed=int((rem+add)*unit<=187105))
if __name__=='__main__':
 out=[bill(*arg) for arg in [(13,1,False),(13,22,False),(12,22,False),(12,22,True)]]
 assert [r['passed'] for r in out]==[1,1,0,1]
 save('routes.tsv',out)
