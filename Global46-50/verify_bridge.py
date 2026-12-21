"""Read-only checks across Global46-50, with only Python's standard library."""
from pathlib import Path
from csv import DictReader
from collections import Counter
from fractions import Fraction as F
from math import isqrt
if not __debug__: raise RuntimeError("enable Python assertions")
root=Path(__file__).resolve().parent
def rows(n,f):
 with (root/f'Global{n}'/f'{f}.tsv').open(encoding='utf-8') as fp:return list(DictReader(fp,delimiter='\t'))
def pick(n,f,**conditions):
 a,=[r for r in rows(n,f) if all(r[k]==str(v) for k,v in conditions.items())]
 return a
def upper(n):return -(-(n*355723497210153602*10**6)//(6*2**741))
def cents(r):return F(r)*10**6
def check():
 assert 187105-7539==179566
 assert all(F(r['all'])<0<F(r['without272_216']) for r in rows(46,'influence'))
 a=pick(46,'joint',name='B243',tag='d_hi',start=-38,step=2)
 b=pick(47,'regular/all23',p=729)
 assert a['floor_global']=='7539' and a['live']=='23'
 assert a['increment_sample']==b['actual']=='92437.838469'
 assert a['exact_hi']==pick(49,'summary',group='retained')['hi']=='41263.949545'
 t=pick(47,'totals',tag='all')
 assert [int(t[k]) for k in ('bases','exact_above','energy','open')]==[1197747,1137399,118,3]
 focus=rows(47,'focus')
 assert len(focus)==118 and {(r['tag'],r['v']) for r in focus if r['outcome']=='open'}=={('56','399'),('112','70'),('112','718')}
 assert pick(47,'regular/ratios',mode='merged',width=4,method='zero',offset=0)['fee']=='170793.711703'
 g=pick(48,'tags',tag='all')
 assert g['paired']=='41269.090302' and g['times4']=='165076.361205'
 assert abs(cents(g['paired'])*4-cents(g['times4']))<=4
 print('PASS 46-48: threshold identity, sign reversal, 118 - 115 = 3, continuous sum')
 hits=rows(48,'input/hits')
 assert hits==rows(49,'input/hits')==rows(50,'input/hits')
 assert len(hits)==len({r['x'] for r in hits})==670 and len({r['panel'] for r in hits})==18
 M=3**83
 cs=Counter(int(r['x'])%M for r in hits)
 high=rows(49,'upper');low=rows(50,'low')
 assert len(high)==28 and len(low)==434 and len(cs)==462
 assert high==rows(50,'ref/upper') and rows(49,'hybrid')==rows(50,'ref/hybrid')
 assert {int(r['c']):int(r['hits']) for r in high+low}==cs
 assert all(int(r['bin'])<4 for r in low) and all(int(r['bin'])>=4 for r in high)
 sub=rows(50,'support');assert Counter(r['size'] for r in sub)=={'3':317,'9':56}
 assert len({int(r['x'])%(M//3) for r in sub})==373
 anchors={r['i']:int(r['x']) for r in sub if r['size']=='9'}
 children=rows(50,'children')
 assert Counter(r['kind'] for r in children)=={'low':117,'below':44,'high':7}
 lowmap={int(r['c']):int(r['bin']) for r in low}
 seen={int(r['x'])%M for r in sub if r['size']=='3'}
 tested=set()
 for r in children:
  key=(anchors[r['i']]+int(r['t'])*(M//3))%M
  assert key not in tested
  tested.add(key)
  if key in lowmap:
   assert r['kind']=='low' and lowmap[key]==int(r['b'])
   seen.add(key)
  else:assert r['kind']==('high' if key in cs else 'below')
 assert seen==lowmap.keys()
 print('PASS 48-50: 670 classes, disjoint 434 + 28, 317 + 56 parents, all 168 children')
 paid=sum(int(r['hi_raw']) for r in rows(49,'hybrid'))
 assert upper(paid)==18214400210
 bills={r['theorem']:int(r['micro']) for r in rows(50,'receipts')}
 assert rows(50,'cross')==rows(50,'thin')
 for count in (4,6):
  for form,tab in [('three','totals'),('nine','thin')]:
   records=[r for r in rows(50,tab) if int(r['moments'])==count]
   assert sum(int(r['n']) for r in records)==434 and len(records)==count//2
   amt=paid+sum(isqrt(int(r['qu'])*int(r['yu'])-1)+1 for r in records)
   assert upper(amt)==bills[f'{form}_{count}_yu']
 for form,tab in [('first','first_terms'),('thinfirst','thin_first')]:
  for cuts in ('0/1/4','0/2/4','0/1/2/4'):
   records=sorted([r for r in rows(50,tab) if r['cuts']==cuts],key=lambda r:int(r['lo']))
   edges=cuts.split('/')
   assert [(r['lo'],r['stop']) for r in records]==list(zip(edges,edges[1:]))
   assert sum(int(r['n']) for r in records)==434
   amt=paid+sum(int(r['mass'])*2**(376+int(r['stop'])) for r in records)
   assert upper(amt)==bills[form+'_'+cuts.replace('/','_')]
 for r in rows(50,'receipts'):
  assert int(r['micro'])+int(r['slack_micro'])==187105*10**6
 print('PASS 49-50: high addend included once, 4/6 moments and first-moment alternatives')
 print('Scope: finite samples and supplied integers only')
if __name__=='__main__':check()
