from local import files,savep
from common import load
from short import *
from random import Random
from statistics import median
from time import perf_counter_ns as clock
import gc
def project(rho,H,t):
 # always from a lag-domain array, using all 5 signed terms
 B=729//t
 L=lagfive(rho[::B],invert(H))
 s=9*B
 c=np.fft.ifft(rho.reshape(81,s)[:,:(s+1)//2],axis=0,norm='forward')
 q=c.real*c.real+c.imag*c.imag
 b=(2*q.sum(axis=1)-q[:,0])*(9*729*t)
 a=L.sum(axis=0)
 return np.array([a@b,fold(a,3)@fold(b,3)])
def do(x,y,m):
 H=abs(trans(y))**2
 if m.startswith('full'):
  z=abs(trans(x))**2
  if 'Lag' in m:return project(invert(z)[::9],H,9)
  a=z.reshape(729,729);K=a.sum(axis=0)
  t=9 if m=='full81' else 3
  Y=(a.reshape(t,729//t,729).sum(axis=0)**2).sum(axis=0)
  return np.array(raw(K,H,Y) if m=='fullDirect' else totals(five(K,H),Y))
 t=3 if m in ['lag3','poly3'] else 9
 u=poly(x,t)
 if m.startswith('lag'):return project(invert(energy(u)),H,t)
 if m=='poly3':
  e=3*energy(u).reshape(243,729)
  K=e.sum(axis=0);Y=np.einsum('ij,ij->j',e,e)
 else:
  K,Y,T=compute(u,m!='poly9')
  if m=='cross':Y=T
 return np.array(totals(five(K,H),Y))
names='fullDirect full81 full243 fullLag81 lag9 lag3 poly9 poly3 cross'.split()
def btype(m):return 81 if m in ('full81','fullLag81','lag9','poly9') else 243
def run():
 out=[];rng=Random(71123);gc.disable()
 for r,x,y in files():
  ref={t:do(x,y,'full'+str(t)) for t in [81,243]}
  for cycle in range(8):
   seq=names.copy();rng.shuffle(seq)
   for j,m in enumerate(seq):
    t=clock();ans=do(x,y,m);dt=clock()-t
    w=max(abs(ans/ref[btype(m)]-1));assert w<1e-9,(m,w)
    if cycle:out.append(dict(case=r['case'],mode=r['mode'],cycle=cycle,index=j,method=m,ns=dt,err=w))
 savep('bench_raw',out)
 summary()
def summary():
 rows=load('bench_raw.tsv')
 assert len(rows)==12*7*len(names) and max(float(r['err']) for r in rows)<1e-9
 by={(t['case'],t['mode'],t['cycle'],t['method']):int(t['ns']) for t in rows}
 assert len(by)==len(rows)
 out=[];det=[]
 for m in names:
  base='full'+str(btype(m))
  def tab(c):
   d=sorted((v,by[k[:3]+(base,)],by[k[:3]+('fullDirect',)]) for k,v in by.items() if k[-1]==m and (not c or k[0]==c))
   assert len(d)==(14 if c else 84)
   z=[v for v,_,_ in d]
   return dict(method=m,V=btype(m),n=len(z),q25=z[len(z)//4],med=median(z),q75=z[3*len(z)//4],speed=f'{median(a/v for v,a,_ in d):.4f}',vs_direct=f'{median(a/v for v,_,a in d):.4f}')
  out.append(tab(None))
  for c in sorted(set(k[0] for k in by)):det.append(dict(case=c,**tab(c)))
 savep('bench',out);savep('timing',det)
if __name__=='__main__':run()
