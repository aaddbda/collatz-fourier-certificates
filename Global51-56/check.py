"""Independent finite ledger checks, Python 3.11+, standard library only."""
from pathlib import Path
from fractions import Fraction as Q
from math import ceil, floor
import csv, hashlib, os, sys, zlib
from collections import Counter
if not __debug__:raise RuntimeError('assertions required')
os.chdir(Path(__file__).resolve().parent)
from scale import A,eps
def read(f):
 with open(f,encoding='utf-8') as a:return list(csv.DictReader(a,delimiter='\t'))
def rows(j,n):return read(f'source/{j}/{n}.tsv')
def save(k,header,out):
 f=Path('cross')/(k+'.tsv')
 s='\t'.join(header.split())+'\n'+''.join('\t'.join(str(i) for i in a)+'\n' for a in out)
 assert f.read_text()==s,f
def fmt(n):return '%d.%06d'%divmod(n,10**6)
m=10**6;H=187105*m;T=3**15;N=18*T
sl=355723497210153601;sd=6<<741
unit=A*eps/(6<<641)
assert Q(sl,sd)<unit<Q(sl+1,sd)
def cost(l,u):return (l*m*sl//sd,ceil(Q(u*m*(sl+1),sd)))
R=read('cross/raw.tsv')
def add(z):return tuple(sum(int(t[k]) for t in z) for k in ['n','a','b_up','lo_raw','hi_raw'])
def part(j,p=None,b=None):
 return [t for t in R if int(t['source'])==j and (p is None or t['panel']==p) and (b is None or int(t['b'])==b)]
types=read('cross/partitions.tsv')
assert len(types)==len({t['panel'] for t in types})==18
assert len(R)==len({(v['source'],v['panel'],v['b']) for v in R})
assert set(t['panel'] for t in R)==set(t['panel'] for t in types)
for p in types:
 assert int(p['open'])+sum(int(p[k]) for k in ['history']+['G'+str(n) for n in range(51,57)])==T
 for n in range(50,57):assert int(p['history' if n==50 else 'G'+str(n)])==add(part(n,p['panel']))[0]
 if '--index' in sys.argv:
  f=Path(sys.argv[sys.argv.index('--index')+1])
  if p==types[0]:allids=zlib.decompress(f.read_bytes());assert len(allids)==N
  k=types.index(p);block=allids[k*T:(k+1)*T];assert hashlib.sha256(block).hexdigest()==p['sha256']
  assert block.count(0)==int(p['open'])
  for n in range(50,57):assert block.count(n)==add(part(n,p['panel']))[0]
print('PASS 18 panel partitions, 258280326 cells','with optional index' if '--index' in sys.argv else 'from supplied counts')
den=(2*3**68-1458)<<376
paid={t['part']:t for t in rows(52,'paid')}
for name,v in [('history',part(50)),('prior_top',part(51,b=14)),('lower_observed',[t for t in part(51) if int(t['b'])<14]),('prior_known',part(50)+part(51)),('new_top',part(52)),('all_top',part(51,b=14)+part(52)),('known',part(50)+part(51)+part(52))]:
 n,a,b,l,u=add(v)
 assert (n,l,u)==tuple(int(paid[name][k]) for k in ('n','lo_raw','hi_raw'))
 assert tuple(map(fmt,cost(l,u)))==(paid[name]['cost_lo'],paid[name]['cost_hi'])
opening=rows(52,'open')
gr={ (v['phase'],v['method']):v for v in rows(52,'goals') }
steps=[]
for j in range(51,57):
 n,a,b,l,u=add([t for t in R if int(t['source'])<=j])
 nn,aa,bb,ll,uu=add(part(j))
 if j<=52:
  t=gr['before' if j==51 else 'after','grid' if j==51 else 'direct']
  w,W=map(Q,(t['Qlo'],t['Qhi']))
  if j==51:
   z=rows(51,'goal')[0]
   assert (w,W)==(Q(z['Qlo']),Q(z['Qhi']))
   assert tuple(int(z[k]) for k in ('covered_lo_micro','covered_hi_micro','sufficient_micro','excess_micro'))==tuple(int(Q(t[k])*m) for k in ('cost_lo','cost_hi','pass_le','fail_ge'))
  assert int(t['Nopen'])==N-n
 else:
  t=rows(j,'goal')[0];w,W=map(Q,(t['qlo'],t['qhi']))
  assert (n,N-n,l,u)==tuple(int(t[k]) for k in ('n','open','lo_raw','hi_raw'))
  assert (a0-aa,b0-bb)==(w*den,W*den)
  for v in rows(j,'panels'):
   if '_' not in v['group'] and v['group']!='all':continue
   pop=part(j,None if v['group']=='all' else v['group'])
   size,wa,wb,cl,cu=add(pop)
   assert size==int(v['n']) and tuple(map(fmt,cost(cl,cu)))==(v['cost_lo'],v['cost_hi'])
   assert Q(v['weight_lo'])<=Q(wa,den)<=Q(wb,den)<=Q(v['weight_hi'])
   ref=next(r for r in opening if r['group']==v['group'] and int(r['b'])==66-j)
   assert (size,Q(wa,den),Q(wb,den))==(int(ref['n']),Q(ref['lo']),Q(ref['hi']))
  edges=rows(j,'edges');line=1<<(100+65-j)
  assert len({r['x'] for r in edges})==len(edges)
  for e in edges:
   assert int(e['lo'])<=int(e['hi'])
   assert int(e['lo'])>line if e['above']=='1' else e['above']=='0' and int(e['hi'])<=line
  assert next(int(v['n']) for v in rows(j,'panels') if v['group']=='strict')==nn-sum(t['above']=='0' for t in edges)
 if j>=52:
  openrows=[v for v in opening if v['group']=='all' and 6<=int(v['b'])<=65-j]
  assert N-n==sum(int(v['n']) for v in openrows)
  assert (w,W)==tuple(sum(Q(v[k]) for v in openrows) for k in ['lo','hi'])
  a0=w*den;b0=W*den
 low,high=cost(l,u)
 assert (floor(unit*l*m),ceil(unit*u*m))==(low,high)
 k=ceil((H-high)/W)-1;z=ceil((H-low)/w)
 assert high+k*W<H<=high+(k+1)*W and low+(z-1)*w<H<=low+z*w
 assert tuple(map(fmt,[low,high,H-high,k,z]))==tuple(t[h] for h in ('cost_lo','cost_hi','room','pass_le','fail_ge'))
 steps.append([j,nn,*map(fmt,cost(ll,uu)),n,N-n,*map(fmt,[low,high,H-high,floor(w*m),ceil(W*m),k,z])])
save('ledger','round added new_lo new_hi paid open cost_lo cost_hi room weight_lo weight_hi pass_le fail_ge',steps)
print('PASS disjoint cost sums, all b=10..13 panel weights, 1438 boundary decisions, strict budget and thresholds')
three=['96_0','96_2','96_5']
out=[]
for p in ['three']+three:
 for b in [14,13,12,11,10,0]:
  ss=[r for r in rows(51,'strata') if (r['panel']==p or p=='three') and (int(r['b'])==b or b==0 and int(r['b'])>=10)]
  pop=[r for r in R if r['panel'] in (three if p=='three' else [p]) and int(r['source'])>50 and (int(r['b'])==b or b==0 and int(r['b'])>=10)]
  n,_,_,l,u=add(pop)
  assert n==sum(int(s['N']) for s in ss)
  est=sum(Q(s['estimate']) for s in ss);lo,hi=cost(l,u)
  mid=Q(lo+hi,2*m)
  out.append([p,b,n,sum(int(s['n']) for s in ss),fmt(int(est*m)),fmt(lo),fmt(hi),'%.3f'%float(100*(est/mid-1))])
save('backtest','panel band n seen estimate actual_lo actual_hi estimate_vs_mid_pct',out)
print('PASS Global51 retrospective test for original three panels, all bands 10 to 14')
for a in out[:6]:print(*a)
