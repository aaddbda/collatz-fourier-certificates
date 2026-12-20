"""Aggregate by tabulated integer weights. No per-point entries needed for settlement."""
from base import *
from panel import LEVELS
TARGET=187105
def fits(x):
 return x*unit.numerator<=TARGET*unit.denominator
def allowance(f):
 if not fits(f(0)):return -1
 l,h=0,1
 while fits(f(h)):l,h=h,2*h
 while h>l+1:
  m=(h+l)//2
  if fits(f(m)):l=m
  else:h=m
 assert fits(f(l)) and not fits(f(l+1))
 return l
def main():
 R=read('ref/class_sums.tsv');C=Counter()
 assert len(R)==670 and [int(r['i']) for r in R]==list(range(670))
 for r in R:
  key=int(r['j']),int(r['d'])
  C[key]=max(C[key],int(r['A']))
 assert len(C)==20 and 1030**2>2*728**2
 z=read('panel_sums.tsv');assert len(z)==len(R)*LEVELS*2
 P=defaultdict(Counter);counts=Counter();seen=set()
 for t in z:
  i,b=int(t['i']),int(t['b']);mode=t['mode']
  assert mode in ('normalized','shared') and 0<=i<len(R) and 1<=b<=LEVELS
  assert (mode,b,i) not in seen;seen.add((mode,b,i))
  r=R[i];j,d,A,B,Z=[int(r[c]) for c in ['j','d','A','B','Z']]
  c=A if mode=='normalized' else C[j,d]
  m=int(t['members']);v=int(t['value'])
  assert 0<=m<=728 and abs(v)<=m*(S+3)*B
  for k,w in [((j,d),1),((0,0),factor(j,d))]:
   h=P[mode,k,b]
   h.update(dict(n=1,A=w*A,Z=w*Z,Q=w*A*B,D=w*c*B,p=w*c*v,abs_p=w*c*abs(v),nz=m))
 totals=[];bins=[];request=[]
 for mode in ('normalized','shared'):
  recur=Counter();nn=0
  for b in range(1,LEVELS+1):
   e=3**b;den=N*S*e;split=raw=0
   for k in [*sorted(C),(0,0)]:
    h=P[mode,k,b];A,Z,Q,D=[h[x] for x in 'AZQD']
    recur[k]=3*recur[k]+h['p']
    mid=Q*S*e+4*recur[k];err=1030*(S+6*e)*D
    assert abs(Z*den-mid)<=err
    U=divup(mid+err,den)
    assert Z<=U
    if k!=(0,0):
     j,d=k;w=factor(j,d)
     raw+=w*en(Z,A,True);split+=w*en(U,A,True)
     bins.append(dict(mode=mode,b=b,j=j,d=d,n=h['n'],exact=fmt(w*en(Z,A,True)),upper=fmt(w*en(U,A,True)),ratio=ratio(U,Z),p=h['p'],D=D,Q=Q,A=A))
     continue
    assert fmt(raw)=='185857.410051' and h['n']==670
    nn+=h['nz']
    base=en(Z,A,True);ceiling=en(U,A,True)
    worst=en(Z+divup(2*err,den),A,True)
    assert base<=ceiling<=worst
    def payppm(eta):
     return en(divup((mid+err)*10**6+2*(e-1)*eta*S*Q,den*10**6),A,True)
    ppm=allowance(payppm)
    totals.append(dict(mode=mode,b=b,members=nn,base20=fmt(raw),upper20=fmt(split),base1=fmt(base),upper1=fmt(ceiling),worst1=fmt(worst),ratio=ratio(U,Z),inside=int(fits(ceiling)),ppm=ppm))
    request.append(dict(mode=mode,b=b,Q=Q,D=D,A=A,p=h['p'],abs_p=h['abs_p'],nz=h['nz'],delta=fmt(divup(4*abs(h["p"]),den*DEN)),sign=(h['p']>0)-(h['p']<0),signed_fraction=ratio(abs(h['p']),h['abs_p']) if h['abs_p'] else '-'))
 save('bills.tsv',totals);save('bins.tsv',bins);save('requests.tsv',request)
 print('PASS',len(totals),'aggregate settlements;',len(bins),'bin checks')
if __name__=='__main__':main()
