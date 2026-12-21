"""Check the aggregate integer payments independently, without solver or ledger."""
from csv import DictReader
from math import isqrt
def load(s):
 with open(s+'.tsv') as f:return list(DictReader(f,delimiter='\t'))
def ceildiv(a,b):return -(-a//b)
def upper(n):return ceildiv(n*355723497210153602*10**6,6*2**741)
def main():
 if not __debug__:raise RuntimeError
 h=sum(int(r['hi_raw']) for r in load('ref/hybrid'))
 bills={r['theorem']:int(r['micro']) for r in load('receipts')}
 for name,file in [('three','totals'),('nine','thin')]:
  for m in [4,6]:
   rows=[r for r in load(file) if int(r['moments'])==m]
   assert len(rows)==m//2 and sum(int(r['n']) for r in rows)==434
   for key in (['yu','yworst'] if name=='three' else ['yu']):
    z=h
    for r in rows:
     q,y=int(r['qu']),int(r[key])
     v=isqrt(q*y-1)+1
     assert (v-1)**2<q*y<=v*v
     z+=v
    bill=upper(z)
    assert bill==bills[f'{name}_{m}_{key}'] and bill<187105*10**6
    print('PASS',name,m,key,bill)
 for cut in ('0/1/4','0/2/4','0/1/2/4'):
  rows=[r for r in load('first_terms') if r['cuts']==cut]
  assert sum(int(r['n']) for r in rows)==434
  amount=upper(h+sum(int(r['mass'])<<(376+int(r['stop'])) for r in rows))
  assert amount==bills['first_'+cut.replace('/','_')]
 for cut in ('0/1/4','0/2/4','0/1/2/4'):
  rows=[r for r in load('thin_first') if r['cuts']==cut]
  assert sum(int(r['n']) for r in rows)==434
  amount=upper(h+sum(int(r['mass'])<<(376+int(r['stop'])) for r in rows))
  assert amount==bills['thinfirst_'+cut.replace('/','_')]
 print('PASS conditional first moments')
if __name__=='__main__':main()
