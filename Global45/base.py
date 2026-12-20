from coefficients import *
from collections import defaultdict,Counter
from math import isqrt
from functools import lru_cache
from itertools import groupby
def divup(x,d):return -((-x)//d)
def sqrtup(x):
 y=isqrt(x)
 return y+(y*y!=x)
@lru_cache(None)
def ord3(i):
 assert i>0
 return 0 if i%3 else 1+ord3(i//3)
def mag(A,p):
 if not A:return -1
 return ((A**p).bit_length()-1)//2
def rows0():
 R={int(r['i']):r for r in read('ref/convolution.tsv')}
 for i,rs in groupby(read('coeff.tsv'),lambda r:int(r['i'])):
  x=[tuple(int(r[c]) for c in ['k','x','y','u','v']) for r in rs]
  assert [a[0] for a in x]==list(range(365))
  r=R.pop(i)
  x0,y0=int(r['F0']),int(r['H0'])
  assert x[0]==(0,x0,0,y0,0)
  assert x0*y0+2*sum(dot(p) for p in x[1:])==int(r['T'])
  yield i,r,x[1:]
 assert not R
def dot(p):
 i,x,y,u,v=p
 return x*u+y*v
def powers(p):
 _,x,y,u,v=p
 return x*x+y*y,u*u+v*v
def cash(r,s):
 return factor(int(r['j']),int(r['d']))*bound(s,int(r['F0']),int(r['H0']),True)
def total(r,t):return int(r['F0'])*int(r['H0'])+2*t
def pack(ps):
 a=b=c=d=A=B=n=0
 for _,x,y,u,v in ps:
  a+=x;b+=y;c+=u;d+=v;A+=x*x+y*y;B+=u*u+v*v;n+=1
 return n,a,b,c,d,A,B
def price(z):
 n,a,b,c,d,A,B=z
 v=n*A-a*a-b*b;w=n*B-c*c-d*d
 assert v>=0 and w>=0
 if n==0:return 0
 return divup(a*c+b*d+sqrtup(v*w),n)
def group(ps,key):
 G=defaultdict(list)
 for p in ps:G[key(p)].append(p)
 return G
def calc(ps,key):
 G=group(ps,key);cs=cen=single=0
 for v in G.values():
  z=pack(v);u=price(z);w=sqrtup(z[-2]*z[-1])
  assert sum(dot(p) for p in v)<=u<=w
  single+=len(v)==1;cs+=w;cen+=u
 return len(G),single,cs,cen
