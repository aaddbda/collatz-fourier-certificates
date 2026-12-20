from plan18 import *
from angles import phase
import struct
def pack(x,m):return struct.pack('<qq',*phase(x,m))
for n in (N,):
 with open('work/twiddle','wb') as fp:
  for t in range(n):fp.write(pack(t,n))
for name,(c,T) in panels.items():
 with open('work/'+name+'.in','wb') as fp:
  for l in range(156):
   for k in range(1,7):fp.write(pack((c<<l)*3**(6-k),q))
with open('work/thirdroots','wb') as fp:
 for n,m in ((729,729),(2187,N*H),(6561,6561)):
  for i in range(n):fp.write(pack(i,m))
for name,(c,T) in panels.items():
 with open('work/'+name+'.third','wb') as fp:
  for l in range(188):
   for k in range(1,7):fp.write(pack((c<<(l+156))*3**(6-k),L))
