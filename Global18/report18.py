from price18 import read,value
from cover import panels,N,H,save,ceil,F
from collections import Counter
import sys
p=read('panels18.tsv');hits=read('hits18.tsv')
assert [r['panel'] for r in p]==list(panels)
rows=[];prior={int(r['x']):r for r in read('prior17.tsv')}
for kind in ('regular','directed'):
 reg=kind=='regular';g=read(kind+'_ledger.tsv')
 expect={int(e['x']):e for e in hits if ('_' in e['panel'])==reg}
 assert len(g)==len(expect)==(670 if reg else 1643)
 for idx,e in enumerate(g):
  x=int(e['x']);i=int(e['i']);t=e['panel'];c,T=panels[t];h=expect.pop(x)
  assert int(e['row'])==idx and e['j']==h['j'] and e['panel']==h['panel'] and e['i']==h['i']
  assert sum(int(e[k]) for k in ['zero','ambiguous','positive','paid'])==729 and int(e['ambiguous'])==0
  assert 0<=int(e['lo'])<=int(e['hi'])
  if x in prior:
   r=prior.pop(x)
   assert int(r['kept'])==729-int(e['paid']) and r['zeros']==e['zero']
   assert max(int(e['lo']),int(r['lo']))<=min(int(e['hi']),int(r['hi']))
 summary=[]
 for m in p:
  t=m['panel']
  if ('_' in t)!=reg:continue
  a=[r for r in g if r['panel']==t];assert len(a)==int(m['selected'])
  assert len(a)+int(m['excluded'])==N*H
  assert int(m['T'])==panels[t][1] and int(m['max_excl'])<=int(m['T'])<<37<int(m['min_hit'])
  s=dict(panel=t,j=m['j'],T=m['T'],classes=len(a),bases=729*len(a))
  for k in ('energy','paid','zero','positive','lo','hi'):s[k]=sum(int(r[k]) for r in a)
  rows.append(s);summary.append(s)
 lo=value(sum(r['lo'] for r in summary));hi=value(sum(r['hi'] for r in summary))
 print(kind,len(summary),'positive',sum(r['positive'] for r in summary),'lo/hi',float(lo),float(hi))
 if reg:
  assert F('1.122017e-27')<lo<hi<F('1.122574e-27')
  assert sum(r['zero'] for r in summary)==641 and sum(r['positive'] for r in summary)==487789
  def scale(e):
   j=int(e['j']);return 2*3**(j-28)-(2*3**6 if j==96 else 0)
  for j in (94,95,96,0):
   sub=[r for r in summary if int(r['j'])==j or j==0]
   x,y=[value(sum(e[k]*scale(e) for e in sub))/6 for k in ('lo','hi')]
   print(j,'classes',sum(r['classes'] for r in sub),'zero',sum(r['zero'] for r in sub),'weighted',float(x),float(y))
   if not j:assert F('36867.013')<x<y<F('36883.767') and y*2000<2001*x
 else:
  assert F('2.684247e-16')<lo<hi<F('2.684836e-16')
  assert sum(r['paid'] for r in summary)==1197744 and sum(r['energy'] for r in summary)==118
  assert sum(r['positive'] for r in summary)==3
  assert {e['u'] for e in read('directed_signs.tsv')}=={e['u'] for e in read('candidates.tsv') if int(e['lower_e24'])>0}
assert not prior
save('summary18.tsv',rows)
print('GLOBAL18 PASS')
