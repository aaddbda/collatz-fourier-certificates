import struct,sys
from math import isqrt,comb
from pathlib import Path
from aggregate import read,save
from collections import Counter
sys.path.insert(0,'input')
from angles import phase,S
def mult(z,v):
 a,b=z;c,d=v
 return ((a*c-b*d)//S,(a*d+b*c)//S)
def unit(theta,mod):
 t=(theta%mod<<48)//mod
 parts=[(t>>i)&255 for i in (40,32,24,16,8,0)]
 z=table[0][parts[0]]
 for k in range(1,6):z=mult(z,table[k][parts[k]])
 return z
def trunc(a,n):return a//n if a>=0 else -((-a)//n)
def calc(x,t):
 layers=[{} for _ in range(7)];layers[0][0]=(1,S,0)
 for y in range(188):
  for k in range(min(6,y+1),0,-1):
   z=3**(6-k)<<(532+y)
   u=mult(unit(x*z,3**96),unit(z*t,3**12))
   layer=layers[k]
   for i,(count,a,b) in layers[k-1].items():
    j=(3*i+2**y)%(3**(k+1));n,b1,b2=layer.get(j,(0,0,0))
    re,im=mult((a,b),u);layer[j]=(n+count,b1+re,b2+im)
 assert len(layers[6])==1458 and sum(n for n,_,_ in layers[6].values())==comb(188,6)
 h=[[0,0] for _ in range(729)]
 for i,(n,x,y) in layers[6].items():
  h[i%729][0]+=trunc(x,n);h[i%729][1]+=trunc(y,n)
 return h
def main():
 global table
 table=[[phase(b,256**(k+1)) for b in range(256)] for k in range(6)]
 x=2356061631136595946883635427050248467696;t=239
 i=next(i for i,line in enumerate(open('input/groups.tsv')) if int(line.split()[0])==x)
 with open('work/k12_22/result.bin','rb') as f:
  f.seek(i*(730*16+729*13*32)+(t+1)*16)
  re,im=struct.unpack('<qq',f.read(16));z=isqrt(re*re+im*im)
  f.seek(i*(730*16+729*13*32)+730*16+t*13*32)
  stored=[int.from_bytes(f.read(32),'little') for _ in range(13)]
 h=calc(x,t);a=[]
 for lag in range(0,365,9):
  re=im=0
  for k,(u,v) in enumerate(h):
   p,q=h[(k+lag)%729];re+=u*p+v*q;im+=u*q-v*p
  a.append(re*re+im*im)
 assert [a[min(j*22%81,-j*22%81)] for j in range(13)]==stored
 save('rebuilt.tsv',[dict(rank=1,x=x,v=t,z=z,**{f'a{k}':v for k,v in enumerate(a)})])
 print('PASS independent peak DP and 13 slots')
if __name__=='__main__':main()
