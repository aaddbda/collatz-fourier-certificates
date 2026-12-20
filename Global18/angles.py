from fractions import Fraction as F
from math import factorial
u=1727978280672223987294508038963491434735662
Q=3**96;G=3**90
S=2**40
def atan(a):return sum(F((-1)**i,(2*i+1)*a**(2*i+1)) for i in range(22))
pi=16*atan(5)-4*atan(239)
P=314159265358979323846;B=10**20
assert F(P,B)<pi-F(17,5**45)<pi+F(17,5**45)<F(P+1,B)
assert F(1,B)+F(22,7)**30/factorial(30)<F(1,S)
def phase(x,m):
    x%=m
    if 2*x>m:x-=m
    r=2*x*P;d=m*B
    # Taylor to 29 at |t| <= pi
    v=[0,0];fac=factorial(29)
    for i in range(30):
        v[i%2]+=(-1)**(i//2)*r**i*d**(29-i)*(fac//factorial(i))
    return tuple(z*S//(d**29*fac) for z in v)
if __name__=='__main__':
    for l in range(156):
        for k in range(1,7):print(*phase((u<<l)*3**(6-k),3**78))
