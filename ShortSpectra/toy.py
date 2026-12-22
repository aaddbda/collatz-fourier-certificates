from short import *
from common import Random
def ac(x):
 # Python Gaussian integers, all intermediate components < 10^6 (exact binary64)
 return np.array([sum(x[(t+s)%len(x)]*x[t].conjugate() for t in range(len(x))) for s in range(len(x))])
def run():
 rng=Random(713)
 count=0
 for m in (1,3,9,27):
  for q in range(8):
   x=[complex(rng.randrange(-4,5),rng.randrange(-4,5)) if t%3 else 0j for t in range(m*9)]
   r=ac(x);u=poly(np.array(x),9)
   assert np.array_equal(r[::9],sum(ac(x[t::9]) for t in units9))
   c=supplement(u,np.exp(-2j*np.pi*np.arange(m)/m))
   assert max(abs(invert(energy(u))-r[::9]))<1e-9
   assert max(abs(invert(c)-r[3::9]))<1e-9
   assert max(abs(invert(c)[::-1].conj()-r[6::9]))<1e-9
   count+=1
 print('PASS exact lag-9 and complex wrap models',count)
 x=np.zeros(N,complex);y=x.copy()
 x[[1,4]]=1;y[[1,2]]=1
 a,b=poly(x,9),poly(y,9)
 assert np.array_equal(energy(a),energy(b))
 assert np.allclose(supplement(a),1) and np.allclose(supplement(b),0)
 for t,w in [(x,13122),(y,8748)]:
  _,_,Y,T,_=full(t,np.zeros(729))
  assert np.max(abs(Y-26244))<1e-7 and np.max(abs(T-w))<1e-7
 print('PASS same lag9, unequal V243: 13122 and 8748')
 # Exact polynomial reduction in Z[X]/(1+X^3+X^6) implements the paired cosine check.
 for e in range(9):
  p=[0]*9;p[0]=1
  for s in range(1,5):
   p[e*s%9]+=1;p[-e*s%9]+=1
  for i in [8,7,6]:
   p[i-3]-=p[i];p[i-6]-=p[i];p[i]=0
  assert p==[9*int(e==0)]+[0]*8
 print('PASS all nine paired shifts reduced exactly')
if __name__=='__main__':run()
