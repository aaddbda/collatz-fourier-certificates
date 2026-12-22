import numpy as np
from common import S, load, savep
def files():
 probes=load('ref/probes.tsv')
 mat=np.memmap('work/words.bin','<c16','r').reshape(len(probes),532170)
 for r,d in zip(probes,mat):
  yield r,d[:-729],d[-729:]
def trans(x):return np.fft.ifft(x)*len(x)
def invert(y):return np.fft.fft(y)/len(y)
def fold(x,r):return x.reshape(r,-1).sum(axis=0)
def bands(x,r):
 # rows j are quotient frequency, columns are residue s, last phase already included in each column
 c=x.reshape(-1,r);q=c.shape[0]
 z=np.fft.ifft(c,axis=0)*q
 return z
def rel(a,b):return float(np.max(np.abs(a-b))/np.max(abs(b)))
