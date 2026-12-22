import numpy as np
from common import load
def read(r):
 idx=next(i for i,v in enumerate(load('ref/probes.tsv')) if v['u']==r['u'])
 a=np.memmap('ref/norms.bin','<u8','r').reshape(12,6,729)[idx]
 return a[:5],a[5]
