"""The only analytic inputs are the bin sums. No per-frequency data."""
from aggregate import read,save,Counter,defaultdict
from math import isqrt
from fractions import Fraction as Q
from scale import A,eps
unit=A*eps/(6*2**641)
def mass(j):return 2*3**(j-28)-1458*(j==96)
def fmt(x,up=True):
 n,r=divmod(x*unit.numerator*10**6,unit.denominator)
 n+=int(up and r!=0)
 return str(n//10**6)+'.'+str(n%10**6).zfill(6)
def root(v):return isqrt(isqrt(v))
def enclose(num,den,Y,direct,up):
 # fourth root, padded outwards. For exact W the numerator represents 2W.
 prec=1<<32
 a=root(num*prec**4//den);r=root((1+direct)*Y*prec**4)
 if up:return ((a+1+600*(r+1))**4+prec**4-1)//prec**4
 return max(0,a-600*(r+1))**4//prec**4
def settle(n):
 assert 3*1458*393**2<(600*54)**2
 ledger=[];rows=[];h=defaultdict(Counter)
 def push(label,z):
  rows.append(dict(scope=label,**{k:fmt(x,not k.endswith('lo')) for k,x in z.items()}))
 for r in read('moments%d.tsv'%n):
  j=int(r['j']);d=int(r['right']);factor=mass(j)*(d<<80)**4
  z={}
  for s in ('lo','hi'):
   def val(k):return int(r[k+'_'+s])
   Y=val('Y');base=val('zero');q=base
   for p in ((27,81,243) if n==243 else (27,81)):
    q+=2*val('s%d'%p)
    z['P%d_'%p+s]=enclose(q,p*2916**2,Y,False,s=='hi')
   if n==243:
    diff=val('odd0')+2*val('odd')
    z['W_'+s]=enclose(3*q-diff,729*2916**2,Y,True,s=='hi')
   z['zero81_'+s]=enclose(base,81*2916**2,Y,False,s=='hi')
   # Nonzero lags are recorded for the integer center, without padding.
   z['nonzero81_center_'+s]=(2*(val('s27')+val('s81'))+int(s=='hi')*(81*2916**2-1))//(81*2916**2)
  ledger.append(dict(j=j,right=d,**z));v={k:x*factor for k,x in z.items()}
  push(f'{j}_{d}',v);h[j].update(v)
 for j in [96,95,94]:push(str(j),h[j])
 push('all',sum(h.values(),Counter()))
 save(f'bounds{n}.tsv',ledger);save(f'corr{n}.tsv',rows)
 print(n,rows[-1])
if __name__=='__main__':
 for n in [81,243]:settle(n)
