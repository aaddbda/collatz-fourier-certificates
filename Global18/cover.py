from plan18 import *
from math import isqrt,ceil,comb
from fractions import Fraction as F
from pathlib import Path
from mask import special,roots,triggers
from collections import Counter
from functools import cache
import struct,csv,sys
if not __debug__:raise RuntimeError('Enable assertions')
# Uniform complex errors in real units
r=1+F(3,S)
assert (1+F(5,S))**6-1<F(31,S)
assert (1+F(33,S))*r**9-1+F(2*(N-1),S*28697814)*r**9+F(2,S)<F(66,S)
assert r**3-1+F(2,S)*(1+r)<F(14,S)
assert (1+F(16,S))**6-1<F(97,S)
assert (1+F(99,S))*r**6-1+F(2*1092,S*1458)*r**6<F(128,S)
assert r**6-1+F(2,S)*5*r**5+F(44,7*2**48)<F(30,S)
assert (1+F(30,S))**2-1+F(2,S)<F(63,S)
assert (1+F(65,S))**6-1<F(391,S)
assert (1+F(393,S))*r**6-1+F(2*1092,S*1458)*r**6+F(2,S)<F(450,S)
assert 486*(3*393)**2<(54*600)**2 and 729*450**4<2340**4
assert comb(156,6)==18161699556 and comb(188,6)==56574476596
from random import Random
def norm(x,y,e):
 z=isqrt(x*x+y*y)
 return max(0,z-e),z+1+e
def save(file,rows):
 with open(file,'w') as fp:
  w=csv.DictWriter(fp,delimiter='\t',fieldnames=list(rows[0]),lineterminator='\n')
  w.writeheader();w.writerows(rows)
src={};by_panel={};old={};active={}
for tag,(c,T) in panels.items():
 if '_' in tag:
  j,i=map(int,tag.split('_'))
  g=3**(96-j);rng=Random(140000+100*i+j)
  while True:
   b=g*rng.randrange(step//g)
   if b%(3*g) and b%3**63 not in (1,3**63-1):break
  assert b==c
 else:j=96
 by_panel[c]=tag
 active[tag]=j
for kind,path,n in [('regular',Path('regular'),670),('directed',Path('.'),1643)]:
 groups=[tuple(map(int,r.split())) for r in open(path/'groups.tsv')]
 assert len(groups)==n and len({x for x,c,i in groups})==n
 src[kind]=groups
 for x,c,i in groups:
  assert x==c+i*step and 0<x<L and (kind=='regular')==('_' in by_panel[c])
 for line in open(path/'fourth.tsv'):
  c,t,x,y,num=map(int,line.split())
  assert num==comb(156,6) and (c,t) not in old
  old[c,t]=(x,y)
assert set(old)=={(c,i%N) for groups in src.values() for _,c,i in groups}
vs=[{x%step for x in roots(i)} for i in range(4)]
V={x%q for x in roots(3)}
spec={x%step for x in special()}
@cache
def fourth(x):return triggers(3,x,q,V)
def scan(tag,dense,vals):
 c,T=panels[tag]
 counts=[0]*7;visits=upper=0;found={};limit=T<<37
 path=Path('work' if dense else '.')/(tag+'.rows')
 rows=path.read_text().splitlines()
 assert len(rows)==N
 for j,line in enumerate(rows):
  t,g,G,r,n,b,*rest=map(int,line.split())
  assert j==t and (g,G)==norm(*vals[t],66) and 0<=b<=limit
  v=rest[:7];hits=rest[7:]
  assert len(v)==7 and len(hits)%3==0 and sum(v)+len(hits)//3==729
  if dense:assert v[:6]==[0]*6 and n==r==0
  else:
   assert all(0<=u<=729 and u%(729//3**l)==0 for l,u in enumerate(v))
   leaves=len(hits)//3+sum(u//(729//3**l) for l,u in enumerate(v))
   assert 2*n==3*leaves-1
   assert (r*G<=limit)==(v[0]==729)
   if v[0]:assert b==r*G
  upper=max(upper,b);visits+=n
  for l in range(7):counts[l]+=v[l]
  for h,f,F2 in zip(hits[::3],hits[1::3],hits[2::3]):
   i=t+h*N
   assert 0<=h<H and 0<=f<=F2 and F2*G>limit and i not in found
   found[i]=(f,F2,g,G)
 assert len(found)+sum(counts)==N*H
 return found,counts,visits,upper
def verify(tag):
 c,T=panels[tag];j=active[tag]
 regular='_' in tag
 assert c not in spec and c%3**63 not in (1,3**63-1)
 assert ''.join(triggers(i,c,step,vs[i]) for i in range(4))==('----' if regular else '---X')
 vals=list(struct.iter_unpack('<qq',Path(tag+'.last').read_bytes()))
 assert len(vals)==N
 p,counts,visits,upper=scan(tag,False,vals)
 d,_,_,umax=scan(tag,True,vals)
 assert set(p)==set(d),(tag,'method difference',p.keys()^d.keys())
 expected={i for _,b,i in src['regular' if regular else 'directed'] if b==c}
 assert set(p)==expected,(tag,'previous list difference',p.keys()^expected)
 changes=0;entries=[]
 for i in sorted(p):
  t=i%N;x=c+i*step
  if not regular:assert fourth(x%q)=='X'
  f,F2,g,G=p[i];y,Y,u,U=d[i]
  assert max(f,y)<=min(F2,Y) and (u,U)==(g,G)
  f=max(f,y);F2=min(F2,Y)
  X,Z=old[c,t];z1,z2=vals[t]
  assert (X-z1)**2+(Z-z2)**2<=121**2
  # Test threshold using the new scans alone.
  if f*g<=T<<37:
   from prooflib import direct
   a,b=direct(x<<156,L)
   f=max(f,int(a*S));F2=min(F2,int(b*S));changes+=1
  assert f<=F2 and f*g>T<<37,(tag,i,f*g/2**37)
  # Intersect the old direct fourth-block enclosure for price only.
  l,r=norm(X,Z,55);gl=max(g,l);gh=min(G,r);assert gl<=gh
  entries.append(dict(panel=tag,j=j,x=x,i=i,f2_lo=f,f2_hi=F2,f3_lo=gl,f3_hi=gh,d_lo=f*g,d_hi=F2*G))
 row=dict(panel=tag,j=j,c=c,T=T,selected=len(p),excluded=sum(counts),nodes=visits,root_pass=counts[0]//729,leaves=counts[6]+len(p),max_excl=upper,dense_max=umax,min_hit=min((e['d_lo'] for e in entries),default=0),refined=changes)
 row.update({'depth'+str(k):v for k,v in enumerate(counts)})
 return row,entries
if __name__=='__main__':
 partial='partial' in sys.argv;summary=[];hits=[]
 for tag in panels:
  if partial and not (Path('work')/(tag+'.rows')).exists():continue
  row,u=verify(tag)
  print(tag,len(u),row['root_pass'],row['leaves'],row['refined'],flush=True)
  summary.append(row);hits.extend(u)
 if not partial:
  assert len(hits)==len({e['x'] for e in hits})==2313
  save('panels18.tsv',summary);save('hits18.tsv',hits)
  for typ in [True,False]:
   sub=[a for a in summary if ('_' in a['panel'])==typ]
   print('regular' if typ else 'directed',len(sub),*[sum(a[k] for a in sub) for k in ('selected','excluded','root_pass','leaves','refined')])
  print('COVER PASS')
