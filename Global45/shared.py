from settle import *
import struct
from pathlib import Path
S=1<<40;N=729;H=4096;DEN=196*2916**2
weights=[14]+[2*(14-i) for i in range(1,14)]
focus=(2356061631136595946883635427050248467696,239)
def factor(j,d):return mass(j)*(d<<80)**4
def ratio(a,b):
 x=(10**6*a+b-1)//b
 return f'{x//10**6}.{x%10**6:06d}'
def qroot(x,n=1):return root((x<<128)//n)
def en(num,y,up,error=320,den=DEN):
 a=qroot(num,den);b=qroot(y)
 return ((a+1+error*(b+1))**4+(1<<128)-1)>>128 if up else max(0,a-error*(b+1))**4>>128
def norm(pair):
 a,b=pair
 return isqrt(a*a+b*b)
def coords():
 hits={int(r['x']):r for r in read('input/hits.tsv')}
 for i,line in enumerate(open('input/groups.tsv')):
  x,c,t=map(int,line.split());r=hits.pop(x)
  assert x==c+t*3**69 and int(r['i'])==t
  yield i,x,r
 assert not hits
def edge(r,raw):
 z=norm(struct.unpack('<qq',raw))
 l=max(z-450,int(r['f2_lo']))*int(r['f3_lo'])<<43
 u=min(z+451,int(r['f2_hi']))*int(r['f3_hi'])<<43
 w=1<<((u-1).bit_length()-3);end=((u-1)//w+1)*w
 assert end-w<l<=u<=end and end%(1<<80)==0
 return end>>80
def charges(z,raw):
 a=[int.from_bytes(raw[k:k+16],'little',signed=True) for k in range(0,448,16)]
 v=[a[j]*a[j]+a[j+1]*a[j+1] for j in range(0,28,2)]
 assert a[0]>0 and a[1]==0 and max(v)==v[0]
 return max(0,z-450)**4,(z+451)**4,sum(h*c for h,c in zip(weights,v)),v[0]
def rows():
 with open('work/class.bin','rb') as f:
  for i,x,r in coords():
   d=edge(r,f.read(16));j=int(r['j']);F=list(struct.iter_unpack('<qq',f.read(729*16)))
   t=[charges(norm(k),f.read(448)) for k in F]
   yield i,x,j,d,t
  assert not f.read(1)
