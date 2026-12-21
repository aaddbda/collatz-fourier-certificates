"""Replay the included tables or give a full Global50 directory. No input is modified."""
import csv, os, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from math import isqrt,ceil
D=Path(__file__).resolve().parent
src=D.parent/'Global50'
if not __debug__:raise RuntimeError('assertions required')
import tempfile
scratch=tempfile.TemporaryDirectory()
D=Path(scratch.name)
os.chdir(src)
sys.path.insert(0,str(src))
from nine import moment, bounds, firstsum
from sums import interval,evaluate
from scale import A,eps
def read(name):
 with open(name+'.tsv') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(name,rows):
 with open(D/(name+'.tsv'),'w') as f:
  w=csv.DictWriter(f,list(rows[0]),delimiter='\t',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def nums(name):
 return [{k:int(v) for k,v in r.items()} for r in read(name)]
def mass(j):return 2*3**(j-28)-1458*(j==96)
def root(v):
 u=isqrt(v)
 return u+(u*u<v)
s=A*eps
scale=ceil(s*2**100)
assert scale==355723497210153602 and __debug__
def micro(v):
 a=ceil(v*scale*10**6/(F(6)*2**741))
 assert a==ceil(v*s*10**6/(6*2**641))
 return a
def fmt(v):
 a=micro(v)
 return f'{a//10**6}.{a%10**6:06d}'
def sumy(x):
 u=isqrt(x['yworst'])
 assert u*u==x['yworst']
 return u
low=nums('moments')
hot=nums('high')
hits=read('input/hits')
high=sum(mass(x['j'])*x['jointu'] for x in hot)
assert high==sum(int(row['hi_raw']) for row in read('ref/hybrid'))
assert (len(low),len(hot),fmt(high))==(434,28,'18214.400210')
assert len({row['i'] for row in low+hot})==462
print('weighted mean Y upper by bin (per triple)')
for b in range(4):
 a=[x for x in low if x['b']==b]
 v=sum(mass(x['j'])*sumy(x) for x in a)
 print(b,len(a),f"{v/sum(mass(x['j']) for x in a)/2**321:.7e}")
assert sum(mass(j)*3**15 for j in range(94,97))==2*3**83*(F(13,9)-F(1,3**62))
print('exact class ratio to 2*3^83 = 13/9 - 3^(-62)')
def panel(x):
 p=hits[x['i']]['panel']
 assert x['j']==int(p[:2])
 return p
panels=sorted({x['panel'] for x in hits})
assert len(panels)==18
sums={p:Counter() for p in panels}
nh=Counter()
for x in hot:
 nh[panel(x)]+=1
 sums[panel(x)]['high']+=6*mass(x['j'])*x['jointu']
cutslist=['024','0124','01234']
for cuts in cutslist:
 key='f'+cuts
 for p in panels:sums[p][key]=sums[p]['high']
 for x in low:
  k=next(int(i) for i in cuts if int(i)>x['b'])
  sums[panel(x)][key]+=6*mass(x['j'])*sumy(x)<<(376+k)
 assert fmt(sum(sums[p][key] for p in panels)//6)==next(r['total'] for r in read('first') if r['cuts']=='/'.join(cuts))
write('panels',[dict(panel=p,high_n=nh[p],**{k:fmt(sums[p][k]) for k in ('high','f024','f0124','f01234')}) for p in panels])
print('high n by conductor',Counter(x['j'] for x in hot),'active panels',len(nh))
for key in ('high','f024','f0124','f01234'):
 strata=[[p for p in panels if p.startswith(str(j))] for j in range(94,97)]
 worst=[max(sub,key=lambda p:sums[p][key]) for sub in strata]
 mean=[sum(sums[p][key] for p in sub)//6 for sub in strata]
 print(key, [fmt(x) for x in mean],fmt(sum(mean)),worst,fmt(sum(sums[p][key] for p in worst)))
e={x['policy']:F(x['upper']) for x in read('expansion') if x['moments']=='4'}
for mode,q,y in [('multi','multi_Q','multi_Y'),('complete','q_only','y_only')]:
 qpart=(e[q]-e['base'])/(e[mode]-e['base'])
 ypart=(e[y]-e['base'])/(e[mode]-e['base'])
 print(mode,'isolated Q, isolated Y, interaction relative to excess',*[f'{float(r):.5%}' for r in (qpart,ypart,1-qpart-ypart)])
# Check every nonempty subset, including the actual calls in the witness ledger.
nine={int(r['i']):r for r in read('nine')}
support={int(r['i']):r for r in read('support')}
witness=read('cross_masks')
tested=set()
changed=changed_error=0
for i,z in nine.items():
 w=int(support[i]['f3_lo'])<<43
 g=int(support[i]['f3_hi'])<<43
 for bit in range(1,8):
  mask={t for t in range(3) if (bit>>t)&1}
  old=bounds(z,mask,w,g)
  fix=interval([moment(z,k,mask,int(k!='Y')) for k in 'IBFY'],[320,450],8)[0]
  assert old['yl']==fix
  legacy=interval([moment(z,k,mask,0) for k in 'IBFY'],[320,450],8)[0]
  changed+=int(legacy!=fix)
  changed_error+=any(moment(z,k,mask,0)!=moment(z,k,mask,1) for k in 'IBF')
  for item in witness:
   if (i,bit)==(int(item['i']),int(item['mask'])):
    tested.add((i,bit))
    assert all(int(item[k])==v for k,v in old.items())
assert len(nine)==56 and changed==0
print('mask requests, distinct, all, intermediate differences, yl differences',len(witness),len(tested),7*len(nine),changed_error,changed)
# Compute all four first sums at BOTH resolutions, and compare three-bin totals to archived amounts.
children=read('children')
single={int(r['i']):r for r in read('single')}
assert len(single)==317 and len(children)==168
def terms(cuts,thin):
 out=[]
 for a,b in zip(map(int,cuts),map(int,cuts[1:])):
  v=n=0
  if thin:
   for i,r in support.items():
    j=int(r['j'])
    if i in single:
     x=evaluate(single[i],dict(panel=str(j),**r))
     assert x['b']==x['bhi']
     if a<=x['b']<b:
      v+=mass(j)*sumy(x)
      n+=1
    else:
     m={int(t['t']) for t in children if int(t['i'])==i and t['kind']=='low' and a<=int(t['b'])<b}
     if m:
      v+=mass(j)*firstsum(nine[i],m)
      n+=len(m)
  else:
   rows=[x for x in low if a<=x['b']<b]
   n=len(rows)
   v=sum(mass(x['j'])*sumy(x) for x in rows)
  name='thin_first' if thin else 'first_terms'
  if cuts!='01234' or not thin:
   claim=next(t for t in read(name) if t['cuts']=='/'.join(cuts) and int(t['lo'])==a)
   assert (v,n)==(int(claim['mass']),int(claim['n']))
  out.append(dict(anchors=373 if thin else 434,cuts=cuts,lo=a,stop=b,n=n,mass=v,upper=fmt(v<<(376+b))))
 assert sum(t['n'] for t in out)==434
 return out
def val(t):return t['mass']<<(376+t['stop'])
lean=['import Init','namespace Review50','set_option maxRecDepth 8192','set_option maxHeartbeats 8000000',
      '-- Supplied finite inputs only. No support, spectra, or analytic error theorem.']
bills=[]
def receipt(name,ts,qy=None):
 expr=[str(high)]+[f"{t['mass']} * 2^{376+t['stop']}" for t in ts]
 total=high+sum(map(val,ts))
 parts=[]
 if qy:
  q,y=qy
  u=root(q*y)
  total+=u
  expr.append(str(u))
  parts.append(f'{q} * {y} ≤ {u}^2')
 cut=micro(total)
 assert cut<187105*10**6
 parts.extend(['('+' + '.join(expr)+f') * {scale} * 10^6 ≤ {cut} * 6 * 2^741',f'{cut} < 187105 * 10^6'])
 lean.append('theorem '+name+' :\n  '+' ∧\n  '.join(parts)+' := by decide +kernel\n#print axioms '+name)
 bills.append(dict(theorem=name,high=fmt(high),raw=total,upper=fmt(total)))
 print(name,fmt(total))
allterms=[]
for thin in (False,True):
 t=terms('0124',thin)
 f=terms('01234',thin)
 allterms.extend(t+f)
 label='thin' if thin else 'three'
 z=[r for r in read('thin' if thin else 'totals') if r['moments']=='6']
 assert [int(r['n']) for r in z]==[r['n'] for r in t]==[237,107,90]
 for a,b in zip(t,z):
  u=root(int(b['qu'])*int(b['yu']))
  assert u==int(b['root'])
  print(label,a['lo'],a['stop'],a['upper'],fmt(u))
 receipt(label+'_hybrid',t[:2],(int(z[2]['qu']),int(z[2]['yu'])))
 receipt(label+'_four',f)
write('first_checks',allterms)
write('supplement',bills)
(D/'ReviewAmounts.lean').write_text('\n\n'.join(lean+['end Review50\n']))

for name in ('ReviewAmounts.lean','supplement.tsv','panels.tsv','first_checks.tsv'):
 assert (D/name).read_bytes()==(Path(__file__).resolve().parent/name).read_bytes(),name
scratch.cleanup()
print('PASS regenerated four supplemental statements and all three tables')
