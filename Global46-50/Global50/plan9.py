from select50 import *
from primes import primes
def nodes():
 g=defaultdict(list)
 for r in read('low.tsv'):
  g[int(r['x'])%(L//9)].append(r)
 return sorted(g.items())
def plan():
 t=nodes();v=[r[0] for c,r in t if len(r)>1]
 assert len(t)==373 and len(v)==56
 ids=[int(r['i']) for r in v]+[272,273]
 sel=read('input/hits.tsv')
 with open('work/nine/tasks','w') as f,open('work/nine/groups.tsv','w') as g:
  for k,i in enumerate(ids):print(k,i,file=f);print(sel[i]['x'],file=g)
 with open('work/nine/moduli','w') as f:
  for p,x in primes(3**13):print(p,x,file=f)
 print('nine',len(v),'+ 2 independent checks')
if __name__=='__main__':plan()
