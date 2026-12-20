"""Read only the aggregate inputs, never any true paired Z or panel coefficients."""
from fractions import Fraction as Fr
from math import isqrt
from settle import read,save,fmt,unit
def ceil(x):return -(-x.numerator//x.denominator)
def r4(n):
 t=isqrt(isqrt(n))
 assert t**4<=n<(t+1)**4
 return t+1
def main():
 inp=read('requests.tsv')
 results=[]
 for mode in ('normalized','shared'):
  parts=[r for r in inp if r['mode']==mode]
  assert len(parts)==18
  levels=Fr()
  for b,r in enumerate(parts,1):
   assert int(r['b'])==b
   Q,D,Y=map(int,(r['Q'],r['D'],r['A']))
   if b==1:base=Q,D,Y
   assert (Q,D,Y)==base and D>=Q>0 and Y>0
   levels+=Fr(4*int(r['p']),(1<<40)*3**b)
   err=D*1030*(Fr(1,3**b)+Fr(6,1<<40))
   z=ceil((Q+levels+err)/729)
   assert z>0
   root=r4((z<<128)//(196*2916**2))+320*r4(Y<<128)
   amount=ceil(Fr(root**4,1<<128))
   results.append(dict(mode=mode,b=b,upper1=fmt(amount),inside=int(amount*unit<=187105)))
 save('certificate.tsv',results)
 print('PASS settlement from aggregate signed inputs only')
if __name__=='__main__':main()
