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

LAYERS=18
NAMES=('F13','F20','F27','F40','B81','B243')
def coeffs(name):
 t=int(name[1:])
 if name[0]=='F':
  return [3*k for k in range(t+1)],[t+1]+[2*(t+1-k) for k in range(1,t+1)]
 return list(range(0,122,243//t)),[1]+[2]*((t-1)//2)
KERNEL={name:coeffs(name) for name in NAMES}
def denom(name):
 return sum(KERNEL[name][1])*2916**2
def divup(a,b):return -(-a//b)
def sqrtup(n):
 r=isqrt(n);return r+int(r*r<n)
def signed(a):
 return ('-' if a<0 else '')+fmt(abs(a))
def fits(x):return x*unit.numerator<=187105*unit.denominator
def fee(name,z,y,up=True,pad=320):return en(z,y,up,pad,denom(name))
