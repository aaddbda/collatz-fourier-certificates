"""Optional floating search. No float enters acceptance."""
from core import *
import numpy as np
def lp(a,mu,neg=True):
 m=len(mu)
 mu=np.array(mu)-1
 C=1-np.cos(2*np.pi/81*np.outer(np.arange(1,41),np.arange(1,41)))
 obj=1-np.array([a[x+1]/a[0] for x in mu])
 if neg:
  C=np.c_[C[:,mu],-C]
  obj=np.r_[obj,-np.ones(40)]
 else:C=C[:,mu]
 n=len(obj)
 t=np.vstack([np.column_stack((C,np.eye(40),np.ones(40))),np.r_[-obj,np.zeros(41)]])
 basic=np.arange(n,n+40)
 for k in range(500):
  i=t[-1,:-1].argmin()
  if t[-1,i]>-1.e-9:break
  h=t[:-1,i]
  j=(np.maximum(0,t[:-1,-1])/np.where(h>1e-9,h,1e-35));j[h<=1e-9]=np.inf;j=j.argmin()
  if h[j]<1e-9:raise ArithmeticError
  t[j,:]/=t[j,i]
  b=t[:,i].copy();b[j]=0
  t-=b[:,None]*t[j,:]
  basic[j]=i
 else:raise ArithmeticError
 out=np.zeros(n+40);out[basic]=t[:-1,-1]
 return ((1-t[-1,-1])*float(unit*a[0]/2916**2),out[:n],t[-1,n:-1])
def support(n,t):return [min(i*t%81,-i*t%81) for i in range(1,n+1)]
def propose():
 rows=ledger()
 W=[sum(factor(*g)*r[1][1][i] for g,r in rows.items()) for i in range(41)]
 pol=[];witness=[]
 for m in (12,13):
  for t in range(1,41):
   if t%3==0:continue
   L=support(m,t)
   _,c,_=lp(W,L)
   a=-c[m:]
   a[np.array(L)-1]+=c[:m]
   pol.append(dict(m=m,step=t,**{f'b{i+1}':round(10**10*v) for i,v in enumerate(a)}))
   if m!=12:continue
   for g,r in sorted(rows.items()):
    z=r[1][1];data=[z[l] for l in range(41)]
    _,_,d=lp(data,L)
    x=1-(1-np.cos(2*np.pi/81*np.outer(np.arange(1,41),np.arange(1,41)))) @ d
    assert np.min(x)>-1e-7 and np.max(x)<1+1e-7
    witness.append(dict(step=t,j=g[0],right=g[1],**{f'y{i+1}':round(10**12*max(0,v)) for i,v in enumerate(x) if i+1 not in L}))
 save('kernels.tsv',pol)
 # Columns have step-dependent identities, store all and mark known entries explicitly.
 save('primal.tsv',[dict(step=r['step'],j=r['j'],right=r['right'],**{f'y{i}':r.get(f'y{i}','*') for i in range(1,41)}) for r in witness])
if __name__=='__main__':propose()
