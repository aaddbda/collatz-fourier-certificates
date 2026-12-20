from math import isqrt
from struct import iter_unpack
import sys
def scores(rec):
 assert len(rec)==729*32
 for t,(u,v,e,h) in enumerate(iter_unpack('<qqQQ',rec)):
  f=isqrt(u*u+v*v);k=isqrt(e+(h<<64))//54
  yield ((f+451)*(k+601),t,max(0,f-450),f+451,max(0,k-600),k+601)
if __name__=='__main__':
 with open('powers.bin','rb') as fp:
  for i in range(670):
   assert len(fp.read(16))==16
   a=sorted(scores(fp.read(729*32)),reverse=True)
   print(*(p[1] for p in (a[243:] if 'tail' in sys.argv else a[:243])))
  assert not fp.read()
