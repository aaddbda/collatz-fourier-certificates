"""Use only the selected rear amplitude intervals to choose the low three-element cosets."""
from common import *
L=3**84
def targets():
 g=defaultdict(list)
 for i,x,r in coords():
  a=int(r['f2_lo'])*int(r['f3_lo'])<<43
  b=int(r['f2_hi'])*int(r['f3_hi'])<<43
  g[x%(L//3)].append((i,a,b,r['panel'],x))
 assert len(g)==462
 rows=[]
 for c,v in sorted(g.items()):
  lo=max(z[1] for z in v);hi=max(z[2] for z in v)
  assert lo>2**94 and lo.bit_length()>=95
  k=(hi**4).bit_length()-377
  assert (lo**4).bit_length()-377==k
  if k>=4:continue
  i,_,_,panel,x=max(v,key=lambda z:z[2])
  rows.append(dict(i=i,c=c,panel=panel,x=x,bin=k,hits=len(v),lo=lo,hi=hi))
 assert len(rows)==434 and Counter(r['bin'] for r in rows)=={0:237,1:107,2:56,3:34}
 return rows
if __name__=='__main__':
 t=targets();save('low.tsv',t)
 print('PASS low',len(t))
