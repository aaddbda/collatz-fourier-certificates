from common import load
from pathlib import Path as P
import struct
def phase():
 from angle50 import phase
 d=P('work')
 with (d/'phases.bin').open('wb') as out:
  for z in load('ref/probes.tsv'):
   for b in range(2):
    x=int(z['u'])
    for l in range(188):
     for k in range(1,7):
      out.write(struct.pack('<qq',*phase((x<<(532-188*b+l))*3**(6-k),3**(96-6*b))))
if __name__=="__main__":phase()
