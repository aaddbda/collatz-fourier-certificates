"""Outward trigonometric checks; the floating proposer is not imported."""
from core import *
from input.angles import phase,S
cos0=[phase(i,81)[0] for i in range(81)]
def lower(i,b):return cos0[i%81]*b-3*abs(b)
def support(m,t):return {idx(k*t) for k in range(1,m+1)}
def kernel(r):
 m=int(r['m']);t=int(r['step']);L=support(m,t);assert len(L)==m and t%3
 a={k:int(r[f'b{k}']) for k in range(1,41)}
 assert all((v>0 if k in L else v<=0) for k,v in a.items())
 n=10**10;B=n-sum(a.values());assert B>=0
 worst=min(B*S+sum(lower(k*x,b) for k,b in a.items()) for x in range(1,81))
 extra=max(0,-(worst//S));B+=extra;n+=extra
 assert all(B*S+sum(lower(k*x,b) for k,b in a.items())>=0 for x in range(81))
 assert B+sum(a.values())==n
 return ({0:81*B,**{k:81*a[k] for k in L}},n)
def certify():
 rows=ledger();witness=defaultdict(dict)
 for r in read('primal.tsv'):
  j,d=key(r);t=int(r['step']);L=support(12,t)
  y,A=rows[j,d][1]
  # Mix one part per million of the true center sequence into a rounded candidate.
  scale=10**18;v=[A[0]*scale]
  for k in range(1,41):
   s=r[f'y{k}']
   if k in L:
    assert s=='*';v.append(A[k]*scale)
   else:
    v.append(999999*int(s)*A[0]+10**12*A[k])
  assert 0<=min(v) and max(v)==v[0]
  assert all(S*v[0]+2*sum(lower(k*x,b) for k,b in enumerate(v[1:],1))>=0 for x in range(1,41)),(j,d,t)
  assert (j,d) not in witness[t]
  witness[t][j,d]=factor(j,d)*((2*sum(v)-v[0])//(scale*DEN))
 out=[]
 for r in read('kernels.tsv'):
  m,t=int(r['m']),int(r['step'])
  poly=kernel(r);upper=cost(rows,poly)
  val=''
  if m==12:
   assert set(witness[t])==set(rows)
   a=sum(witness[t].values());val=fmt(a,False)
   assert upper>=a and a*unit>187105
  out.append(dict(m=m,step=t,lower_relax=val,upper=fmt(upper),padding=poly[1]-10**10))
 assert len({(r['m'],r['step']) for r in out})==54 and len(witness)==27
 save('certificates.tsv',out)
 print('12 relaxed minimum lower',min((Q(r['lower_relax']),r['step']) for r in out if r['m']==12))
 print('13 upper',min((Q(r['upper']),r['step']) for r in out if r['m']==13))
if __name__=='__main__':certify()
