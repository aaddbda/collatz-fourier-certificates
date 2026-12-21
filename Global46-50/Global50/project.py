"""Integer spectral coefficients for the block pair and the two outer harmonics."""
from common import *
from primes import primes
from cyclic import autocorr,square
from math import prod
from multiprocessing import get_context
from time import sleep
import os,sys,hashlib
R=N*N;n=3*N;D=243*2916**2
P=[p for p,g in primes()];mod=prod(P)
weights=[(mod//p)*pow(mod//p,-1,p) for p in P]
assert mod>2**275
def reconstruct(r,weights=weights,mod=mod):
 x=sum(a*b for a,b in zip(r,weights))%mod
 if x>mod//2:x-=mod
 assert abs(x)<2**270
 return x
def spectra(i,T=3):
 n=N*T;P=[p for p,g in primes(3**12 if T==3 else 3**13)];mod=prod(P)
 weights=[(mod//p)*pow(mod//p,-1,p) for p in P]
 path=Path("work" if T==3 else "work/nine")/("z%d.bin"%i)
 data=path.read_bytes()
 assert len(data)==16*(6*n+T)
 raw=list(struct.iter_unpack('<qq',data))
 b=[None]*n;h=[None]*n;g=[None]*T
 for j in range(n):
  z=[raw[n+T+n*u+j] for u in range(5)]
  assert all(0<=x<p and 0<=y<p for (x,y),p in zip(z,P))
  b[(j<<532)%n]=tuple(reconstruct(v,weights,mod) for v in zip(*z))
  h[(j<<344)%n]=raw[j]
 for j in range(T):g[(j<<156)%T]=raw[n+j]
 assert b[0][0]>0 and b[0][1]==0 and all(b[i][0]==b[-i][0] and b[i][1]==-b[-i][1] and dot(b[i],b[i])<=b[0][0]**2 for i in range(n))
 return b,h,g,hashlib.sha256(data).hexdigest()
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def spectrum(v):
 x,y=map(list,zip(*v));a,c=autocorr(x,y)
 r,s=square(a,c)
 return list(zip(r,s)),list(zip(a,c))
def pair(a,b):
 # The sign of the imaginary component is checked by the independent mixed moment.
 x,y=a;z,w=b
 return x*z-y*w,x*w+y*z
def harmonics(b,t):
 out=[]
 for u in range(2):
  x=y=0
  for j,(a,c) in enumerate(b):
   r,s=t[(u*N-j)%n];x+=a*r-c*s;y+=a*s+c*r
  if u==0:assert y==0 and x>0
  out.append((x,y))
 return out
def result(i):
 b,h,g,digest=spectra(i)
 tau,_=spectrum(h);sig,ac=spectrum(g)
 assert sig[0][1]==ac[0][1]==0
 assert sig[1]==(sig[2][0],-sig[2][1])
 for z in (tau,):
  assert all(z[j]==(z[-j][0],-z[-j][1]) for j in range(n))
 ans=dict(i=i,digest=digest)
 for name,z in [('B',b[::N]),('F',tau[::N]),('Y',harmonics(b,tau)),('Q',sig),('A',ac)]:
  a=z[0][0];x,y=z[1]
  assert a>=0 and a*a>=x*x+y*y
  ans[name+'0']=a;ans[name+'r']=x;ans[name+'i']=y
 return ans
def build():
 ids=[int(r['i']) for r in read('low.tsv')]
 if 'test' in sys.argv:
  for i in [272,247,531,273]+ids[:5]:
   row=result(i);print(i,row['Y0'].bit_length(),row['Q0'].bit_length())
  return
 def stream():
  for i in ids:
   file=Path('work/z%d.bin'%i)
   if 'stream' in sys.argv:
    while not file.exists() or file.stat().st_size<16*(6*n+3):sleep(1)
   yield i
 out=[]
 with get_context('fork').Pool(int(os.getenv('PROJECT_JOBS','3'))) as pool:
  for rec in pool.imap(result,stream(),chunksize=4):
   out.append(rec)
   if len(out)%32==0:print('projected',len(out),flush=True)
 save('spectra.tsv',out)
 print('PASS transformed',len(out))
if __name__=='__main__':build()
