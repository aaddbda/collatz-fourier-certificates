from precise_angles import S as R,phase
from angles import S,Q,G
from math import isqrt,ceil,comb
from fractions import Fraction as F
from budget import a,nu,charge
from functools import cache
rho=1+F(3,R)
assert (1+F(5,R))**6-1<F(31,R)
assert (1+F(33,R))*rho**6-1+F(2*1092,1458*R)*rho**6+F(2,R)<F(60,R)
def dp(b,q):
 v=[{0:(R,0,1)}]+[{} for _ in range(6)]
 for l in range(188):
  for k in range(6,0,-1):
   c,d=phase((b<<l)*3**(6-k),q)
   for i,(x,y,n) in v[k-1].items():
    j=(3*i+(1<<l))%3**(k+1)
    X,Y,m=v[k].get(j,(0,0,0))
    v[k][j]=X+(x*c-y*d)//R,Y+(x*d+y*c)//R,n+m
 assert len(v[6])==1458 and sum(n for x,y,n in v[6].values())==comb(188,6)
 return [(j,x//n,y//n) for j,(x,y,n) in v[6].items()]
roots=[phase(i,729) for i in range(729)]
def fft(v):
 n=len(v)
 if n==1:return v
 sub=[fft(v[r::3]) for r in range(3)];ans=[]
 for k in range(n):
  X=Y=0
  for r in range(3):
   x,y=sub[r][k%(n//3)]
   c,d=roots[(k*r*(729//n))%729]
   X+=(x*c-y*d)//R;Y+=(x*d+y*c)//R
  ans.append((X,Y))
 return ans
def norm(x,y):
 z=isqrt((x//1458)**2+(y//1458)**2)
 return F(max(0,z-60),R),F(z+61,R)
def direct(b,q):
 v=dp(b,q);return norm(sum(x for j,x,y in v),sum(y for j,x,y in v))
def refine_job(job):
 u,j,g,G3=job
 v=[(0,0)]*729
 for i,x,y in dp(u<<532,Q):
  a0,b0=v[i%729];v[i%729]=(a0+x,b0+y)
 z=[norm(x,y) for x,y in fft(v)]
 k=sum(l*l for l,r in z);K=sum(r*r for l,r in z)
 w=sum(l**4 for l,r in z);W=sum(r**4 for l,r in z)
 f,h=direct(u<<344,G);l,r=direct(u<<156,3**84)
 dl=l*2**43*g/S;du=r*2**43*G3/S
 def p(w,k,kx,f):return max(w**3,a*w*w/k)/(3*nu**2)+2*nu*f**6/3+charge(j)*kx*f*f
 x=((dl*f)**4*w-p(W,k,K,h))*S**16
 y=((du*h)**4*W-p(w,K,k,f))*S**16
 assert x<=y
 return u,max(0,x.numerator//x.denominator),max(0,ceil(y))
