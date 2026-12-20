"""Independent evaluation of one base point from the two folded spectra."""
from base import *
from input.angles import phase
@lru_cache(None)
def table():
 return [phase(k,N) for k in range(N)]
def sample(ps,zero,t,side):
 r=pow(2,532,N)*t%N
 mid=zero*S;err=0
 for p in ps:
  x,y=p[side:side+2]
  c,s=table()[p[0]*r%N]
  mid+=2*(x*c-y*s);err+=6*(abs(x)+abs(y))
 assert mid+err>=0
 return max(0,mid-err),mid+err
def main():
 i,r,ps=next(row for row in rows0() if row[0]==273)
 x,t=focus;assert int(r['x'])==x and r['d']=='40960' and r['j']=='96'
 f=sample(ps,int(r['F0']),t,1);h=sample(ps,int(r['H0']),t,3)
 def physical(rng,den,pad):
  l,u=[qroot(z,S*den) for z in rng]
  return max(0,l-(pad<<32)),u+1+(pad<<32)
 l,u=physical(f,denF,210);a,b=physical(h,denH,240)
 lo=(l*a)**4>>256;hi=divup((u*b)**4,1<<256)
 fac=factor(96,40960);p=read('peakcheck.tsv')[0];m=read('peak.tsv')[0]
 # Check unrounded intersection with the legacy and the refined point enclosures.
 old=read('ref/rebuilt.tsv')[0]
 z=int(old['z'])
 h0=sum(w*int(old['a'+str(k)]) for k,w in enumerate(weights))
 L=en((z-450)**4*h0,(z-450)**4,False,600);U=en((z+451)**4*h0,(z+451)**4,True,600)
 l2=en(int(m['ylo'])*int(m['h']),int(m['ylo']),False)
 u2=en(int(m['yhi'])*int(m['h']),int(m['yhi']),True)
 assert max(lo,L,l2)<=min(hi,U,u2)
 assert (fmt(fac*L,False),fmt(fac*U),fmt(fac*l2,False),fmt(fac*u2))==tuple(p[k] for k in ('old_lo','old_hi','new_lo','new_hi'))
 T=int(r['T'])
 ans=dict(i=i,x=x,v=t,lo=fmt(fac*lo,False),hi=fmt(fac*hi),center_share_lo=lower(f[0]*h[0],S*S*N*T),center_share_hi=ratio(f[1]*h[1],S*S*N*T),common_lo=fmt(fac*max(lo,L,l2),False),common_hi=fmt(fac*min(hi,U,u2)))
 save('peak_spectral.tsv',[ans]);print('PASS peak',ans)
def lower(a,b):
 q=a*10**6//b
 return f"{q//10**6}.{q%10**6:06d}"
if __name__=='__main__':main()
