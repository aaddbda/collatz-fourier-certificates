"""Toy group-ring checks for the carry, exact product, counts and error constants."""
from math import comb
from coefficients import *
def toy(n,wrong=False):
 # Integer Laurent exponents, no frequencies or floating trig needed.
 a=[[((3*j+7*i+i*j+2)%17)-6 for j in range(n)] for i in range(n)]
 b=[(i**3+2*i+4)%13-5 for i in range(n)]
 for l in range(n):
  acc=[0]*n;stripped=[0]*n
  for i in range(n):
   k=(i+l)%n
   for r,x in enumerate(a[i]):
    for s,y in enumerate(a[k]):
     diff=(k+s*n)-(i+r*n)
     assert (diff-l)%n==0
     acc[((diff-l)//n)%n]+=x*y
     stripped[(s-r-(not wrong and i+l>=n))%n]+=x*y
  if acc!=stripped:return False
  p=[sum(b[i]*b[(i+j)%n] for i in range(n)) for j in range(n)]
  v=sum(sum(acc[i]*p[(u-i)%n] for i in range(n))**2 for u in range(n))
  w=sum(sum(p[i]*p[(i+k)%n] for i in range(n))*sum(acc[i]*acc[(i+k)%n] for i in range(n)) for k in range(n))
  assert v==w
 return True
def check():
 for n in [3,9,27]:
  assert toy(n) and not toy(n,True)
 for b in [1,729]:
  x=[((i*i+29*i+17)%839-419)*(1<<64) if i<b else 0 for i in range(729)]
  y=[((14*i+23)%991-700)*(1<<66) for i in range(729)]
  assert conv(x,y)==[sum(x[i]*y[(j-i)%729] for i in range(729)) for j in range(729)]
 # Verify transition counts and the six layer cardinality maxima in integer recursion.
 sizes=[]
 for extra in (0,5):
  dp=[{} for _ in range(7)];dp[0][0]=1;steps=0
  for j in range(188):
   for k in range(6,0,-1):
    m=3**(k+1+extra);offset=pow(2,j,m)
    prev=dp[k-1];to=dp[k];steps+=len(prev)
    for i,c in prev.items():
     u=(3*i+offset)%m;to[u]=to.get(u,0)+c
  assert all(sum(p.values())==comb(188,k) for k,p in enumerate(dp))
  if extra:assert [max(p.values()) for p in dp[1:]]==[1,9,117,1446,16839,168969]
  sizes.append(steps)
 assert sizes==[129567,27644164]
 print('PASS signed cyclic convolution, wraparound, counts',sizes)
if __name__=='__main__':check()
