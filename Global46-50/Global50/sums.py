"""Read projected coefficients plus a single rear anchor per selected coset.
No precomputed per-class values or old bin assignments are used in this stage."""
from common import *
from math import prod
from collections import Counter
from select50 import L
D=243*2916**2
den={'B':D*H**4,'F':(1458*H)**4,'Q':1458**4,'I':1}
den['Y']=den['B']*den['F']
def get(row,key):
 if key=='I':return (1,0,0)
 return tuple(int(row[key+x]) for x in ('0','r','i'))
def jet(a,b):return a[0]*b[0]+2*(a[1]*b[1]+a[2]*b[2])
def root8(a,b):return isqrt(isqrt(isqrt((a<<256)//b)))
def interval(vals,pads,degree,w=1,z=1):
 rootfun=root8 if degree==8 else qroot
 prec=32*degree
 K=(1<<len(pads))-1;assert len(vals)==K+1
 m=rootfun(*vals[K]);err=0
 for idx,(num,d) in enumerate(vals[:-1]):
  err+=prod(p for i,p in enumerate(pads) if (idx>>i)&1==0)*(1+rootfun(num,d))
 return (max(0,m-err)*w)**degree>>prec,divup(((m+err+1)*z)**degree,1<<prec)
def cubeceil(a,x,y):
 # Largest squared norm = a + largest root of u^3-3 r^2 u-2 Re(z^3).
 r=x*x+y*y;v=2*x*(x*x-3*y*y)
 def ge(m):
  u=(1458*m)**2-a
  return u>=0 and u*u>=r and u**3-3*r*u>=v
 l=0;h=2*S
 assert not ge(l) and ge(h)
 while h-l>1:
  k=(h+l)//2
  if ge(k):h=k
  else:l=k
 return h
def evaluate(rec,anchor):
 j=int(anchor['panel'][:2]);w=int(anchor['f3_lo'])<<43;z=int(anchor['f3_hi'])<<43
 k=cubeceil(*get(rec,'A'))
 # The direct third-block recurrence accumulates at most 193+2 units of error.
 # Keep the historically looser 450 allowance for moment enclosures.
 lo=max(0,k-196)*w;hi=(k+195)*z
 b0=(lo**4).bit_length()-377;b1=(hi**4).bit_length()-377
 a=dict(i=int(rec['i']),j=j,b=b0,bhi=b1,peaklo=lo,peakhi=hi)
 vals={t:get(rec,t) for t in 'IBFYQ'}
 def mix(x,y):
  s=jet(vals[x],vals[y]);assert s>=0
  return 3*N*s,den[x]*den[y]
 def ynorm(key,mode):
  v=vals[key];u=jet(v,v)
  if mode=='zero':u=v[0]**2
  if mode=='worst':u=3*v[0]**2
  return 3*N*N*u,den[key]**2
 a['ql'],a['qu']=interval([(3,1),(3*jet(vals['Q'],vals['Q']),den['Q']**2)],[450],8,w,z)
 a['yl'],a['yu']=interval([ynorm(t,'both') for t in 'IBFY'],[320,450],8)
 # Nonnegative Y: sum Y² <= (sum Y)², no nonzero harmonic of Y required.
 u,v=interval([mix(t,'I') for t in 'IBFY'],[320,450],4)
 a['y0l']=u*u//3;a['y0u']=divup(v*v,3);a['yworst']=v*v
 assert a['yl']<=a['yworst'] and a['y0l']<=a['yu']
 a['jointl'],a['jointu']=interval([mix(t,h) for h in 'IQ' for t in 'IBFY'],[320,450,450],4,w,z)
 # Class-parent projection bounds for the signed mixed term.
 l,h=interval([(3,1),(3*vals['Q'][0],den['Q'])],[450],4,w,z)
 a['q0l']=l*l//3;a['q0u']=divup(h*h,3)
 a['meanl']=l*u//3;a['meanu']=divup(h*v,3)
 assert a['ql']<=h*h and a['q0l']<=a['qu']
 return a
def data():
 return [{k:int(x) for k,x in r.items()} for r in read('moments.tsv')]
def main():
 anchors=read('input/hits.tsv');rows=[]
 for r in read('spectra.tsv'):
  i=int(r['i']);rows.append(evaluate(r,anchors[i]))
 print('cubic bins',Counter((r['b'],r['bhi']) for r in rows))
 assert len(rows)==434 and all(r['b']==r['bhi'] and r['peaklo']>2**94 for r in rows)
 save('moments.tsv',rows)
if __name__=='__main__':main()
