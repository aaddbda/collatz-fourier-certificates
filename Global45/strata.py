"""Independent reconstruction by nearest-grid rounding, retaining order and magnitude."""
from base import *
from input.angles import phase
from panel import LEVELS
import multiprocessing as mp
import os
def init():
 global spectrum
 z=[phase(i,729) for i in range(729)]
 spectrum=[tuple(zip(*(z[k*v%729] for v in range(729)))) for k in range(1,365)]
def rebuild(data):
 i,A,B,p=data
 a=[q[1] for q in p];h=[q[2] for q in p]
 assert sum(a)==A and sum(h)==B
 D=A<<40
 tab=defaultdict(lambda:[0]*LEVELS);count=[0]*LEVELS
 def scalar(v,w):
  return sum(x*y for x,y in zip(v,w))
 for k,(rc,rs) in enumerate(spectrum,1):
  x,y=scalar(a,rc),-scalar(a,rs)
  power=x*x+y*y
  magbin=0
  while magbin<6 and (power<<(2*magbin+2))<D*D:magbin+=1
  # 0 means at least 1/2, 6 is below 1/64.
  tab0=tab[ord3(k),magbin]
  for z,w in ((x,scalar(h,rc)),(y,-scalar(h,rs))):
   numer=max(-D,min(z,D));prev=0
   for b in range(LEVELS):
    numer*=3
    q,r=divmod(numer,2*D)
    if r>D or (r==D and 3*prev>q):q+=1
    digit=q-3*prev
    assert -1<=digit<=1
    if digit:tab0[b]+=digit*w;count[b]+=1
    prev=q
 return i,dict(tab),count
def main():
 R=read('ref/class_sums.tsv')
 old={(int(r['i']),int(r['b'])):(int(r['value']),int(r['members'])) for r in read('panel_sums.tsv') if r['mode']=='normalized'}
 hist=Counter();magn=Counter();ab=Counter();cls=Counter()
 def jobs():
  for i,x,j,d,p in rows():
   r=R[i];assert r['x']==str(x)
   yield i,int(r['A']),int(r['B']),p
 with mp.Pool(int(os.getenv('JOBS','10')),initializer=init) as pool:
  for i,tab,count in pool.imap(rebuild,jobs(),chunksize=2):
   r=R[i];w=factor(int(r['j']),int(r['d']))*int(r['A'])
   for b in range(1,LEVELS+1):
    assert (sum(t[b-1] for t in tab.values()),count[b-1])==old.pop((i,b))
    by=Counter()
    for (a,m),t in tab.items():
     v=w*t[b-1]
     hist[b,a,m]+=v;ab[b,a,m]+=abs(v);by[a]+=v
    for a,v in by.items():cls[b,a]+=abs(v)
 assert not old
 results=[];orders=[]
 for b in range(1,LEVELS+1):
  for a in range(6):
   k=sum(hist[b,a,m] for m in range(7))
   orders.append(dict(b=b,ord=a,p=k,abs_classes=cls[b,a],sign=(k>0)-(k<0),delta=fmt(divup(4*abs(k),3**b*N*S*DEN))))
   for m in range(7):
    k=hist[b,a,m]
    results.append(dict(b=b,ord=a,mag=m,p=k,abs_classes=ab[b,a,m],sign=(k>0)-(k<0),delta=fmt(divup(4*abs(k),3**b*N*S*DEN))))
 save('strata.tsv',results);save('orders.tsv',orders)
 print('PASS independent nearest grid, 670 classes, 6 orders, 7 magnitude strata')
if __name__=='__main__':main()
