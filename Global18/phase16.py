from angles import phase
from functools import lru_cache
import struct
# First 48 binary places split into six octets
with open('roots.bin','wb') as f:
 def add(a,b):
  f.write(struct.pack('<qq',*phase(a,b)))
 for i in range(729):add(i,729)
 for k in range(6):
  for i in range(256):add(i,1<<(8*k+8))
with open('phase.bin','wb') as f:
 for line in open('groups.tsv'):
  x=int(line.split()[0])
  for j,(n,s) in enumerate([(188,532),(188,344),(188,156),(156,0)]):
   m=3**(96-6*j)
   for l in range(n):
    for k in range(1,7):
     a=((x<<(l+s))*3**(6-k))%m
     f.write(struct.pack('<Q',(a<<48)//m))
with open('shift.bin','wb') as f:
 for l in range(188):
  for k in range(1,7):
   for t in range(729):
    a=((t<<(532+l))*3**(6-k))%3**12
    f.write(struct.pack('<Q',(a<<48)//3**12))
