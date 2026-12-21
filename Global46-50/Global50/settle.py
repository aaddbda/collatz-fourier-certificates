"""The only analytic inputs are the bin sums. No per-frequency data."""
from aggregate import read,save,Counter,defaultdict
from math import isqrt
from fractions import Fraction as Q
from scale import A,eps
unit=A*eps/(6*2**641)
def mass(j):return 2*3**(j-28)-1458*(j==96)
def fmt(x,up=True):
 n,r=divmod(x*unit.numerator*10**6,unit.denominator)
 n+=int(up and r!=0)
 return str(n//10**6)+'.'+str(n%10**6).zfill(6)
def root(v):return isqrt(isqrt(v))
def enclose(num,den,Y,direct,up):
 # fourth root, padded outwards. For exact W the numerator represents 2W.
 prec=1<<32
 a=root(num*prec**4//den);r=root((1+direct)*Y*prec**4)
 if up:return ((a+1+600*(r+1))**4+prec**4-1)//prec**4
 return max(0,a-600*(r+1))**4//prec**4
