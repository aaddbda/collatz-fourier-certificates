from math import isqrt
import sys
if not __debug__:raise RuntimeError
H=[set() for i in range(4)]
Q=[3**(96-6*i) for i in range(4)]
N=[188,188,188,156]
for row in open("bases.tsv").read().splitlines()[:-1]:
 k,x=map(int,row.split());H[k].update((x,Q[k]-x))
def roots(i):
 q=Q[i]
 for h in range(1,N[i]):
  z=2**h-1;g=1
  while z%3==0:g*=3;z//=3
  u=pow(z,-1,q//g)
  for x in H[i]:
   if x%g:continue
   b=x//g*u%(q//g)
   for k in range(g):yield b+k*(q//g)
def check(i,j):
 assert i<j
 q=Q[j];step=6 if j==1 else 20
 # x_i 2^(e_j-e_i) = x_j mod q. Write offset difference as lo+g*step-r.
 lo=2-N[i];hi=N[j]-2
 V={b*(1<<r)%q for b in roots(j) for r in range(step)}
 up=pow(2,lo,q)
 cnt=0
 for b in roots(i):
  x=b*up%q
  for t in range(lo,hi+step,step):
   if x in V:cnt+=1
   x=(x<<step)%q
 assert cnt==0
 print(i,j,len(V),cnt,flush=True)
if __name__=="__main__":
 for i in range(3):
  for j in range(i+1,4):check(i,j)
