from base import *
from fold import octant
from masks import split
from panel import digits
from random import Random
def main():
 g=Random(45)
 assert [ord3(3**i) for i in range(6)]==list(range(6)) and mag(0,1)==-1
 for n in range(50):
  ps=[(k,*(g.randrange(-43,44) for _ in range(4))) for k in range(1,n+1)]
  assert price(pack(ps))>=sum(map(dot,ps))
  assert calc(ps,lambda p:p[0])[-1]==sum(map(dot,ps))
  assert list(map(dot,ps))==list(map(dot,map(octant,ps)))
  assert price(pack([(1,1,0,-2,0)]*n))==-2*n
  assert price(pack([(1,0,0,2,1)]*n))==0
 for z in range(-100,101):
  d,m,r=split([z,-z,0])
  assert d*m[0]+r[0]==z and d*m[1]+r[1]==-z
  prev=0
  for b,(v,c) in enumerate(digits([z*S],[1],100),1):
   prev=3*prev+v
   assert c==abs(v) and abs(3**b*z-2*prev*100)<=100
 for r,z in zip(read('certificate.tsv'),read('bills.tsv'),strict=True):
  assert all(r[k]==z[k] for k in r)
 assert Path('peakcheck.tsv').read_bytes()==Path('ref/peakcheck.tsv').read_bytes()
 for r,z in zip(read('certificate.tsv'),[t for t in read('energy.tsv') if t['method']=='simple'],strict=True):
  assert r['upper1']==z['upper'] and r['inside']==z['inside']
 print('PASS edge cases, signed rounding, 36 independent settlements and peak')
if __name__=='__main__':main()
