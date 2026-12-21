from fractions import Fraction as F
from math import ceil,comb
if not __debug__:raise RuntimeError
def root(x,n=3,bits=96):
    y=x*2**(bits*n)
    a=0;b=1<<((ceil(y).bit_length()+n-1)//n)
    while b-a>1:
        c=(a+b)//2
        if c**n>=y:b=c
        else:a=c
    assert (b-1)**n<y<=b**n
    return F(b,2**bits)
m=3**96;G=m//729
hist=[tuple(map(int,s.split())) for s in open('input/hist.tsv')]
assert sum(t for x,t in hist)==2*3**15 and sum(x*t for x,t in hist)==comb(156,6)
v=[[0]*2187 for _ in range(7)]
v[0][0]=1
for x in range(188):
    for j in range(6,0,-1):
        for i,n in enumerate(v[j-1]):
            if n:v[j][(3*i+pow(2,x,2187))%2187]+=n
c=[n for i,n in enumerate(v[6]) if i%3]
assert sum(c)==comb(188,6) and min(c)==36905335
r=sum(F(1,1458**2*n) for n in c)
dr=r**3*sum(F(t,(2*3**15)**2*x) for x,t in hist)
A=1/(m*dr**2);eps=F(1,2**172);a=F(243,160)
