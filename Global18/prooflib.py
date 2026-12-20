from angles import Q,G,S,phase
from budget import F,a,nu,A,eps,Y,charge,comb
from mask import triggers,roots,special
from math import isqrt
from functools import lru_cache
assert (1+F(5,S))**6-1<F(31,S)
def dp(b,q):
    v=[{0:(S,0,1)}]+[{} for k in range(6)]
    for l in range(188):
        for k in range(6,0,-1):
            c,d=phase((b<<l)*3**(6-k),q)
            for i,(x,y,n) in v[k-1].items():
                j=(3*i+(1<<l))%3**(k+1)
                X,Z,m=v[k].get(j,(0,0,0))
                v[k][j]=X+(x*c-y*d)//S,Z+(x*d+y*c)//S,n+m
    assert len(v[6])==1458 and sum(n for x,y,n in v[6].values())==comb(188,6)
    return [(j,x//n,y//n) for j,(x,y,n) in v[6].items()]
def norm(x,y):
    z=isqrt(x*x+y*y)
    return F(max(0,z-50),S),F(z+51,S)
def direct(b,q):
    r=dp(b,q)
    return norm(sum(x for i,x,y in r)//1458,sum(y for i,x,y in r)//1458)
def all0(u):
    data=dp(u<<532,Q)
    rs=[phase(i,729) for i in range(729)]
    for h in range(729):
        X=Z=0
        for j,x,y in data:
            c,d=rs[h*j%729]
            X+=(x*c-y*d)//S;Z+=(x*d+y*c)//S
        yield norm(X//1458,Z//1458)
def check(u,j,fixed):
    assert u%3**(96-j)==0 and u%3**(97-j) and u not in {x%G for x in special()}
    for i in range(4):
        q=min(G,3**(96-6*i))
        label=triggers(i,u,q,{x%q for x in roots(i)})
        print('block',i,label)
        assert label==('X' if i==3 and j==96 else '-')
    v=list(all0(u))
    f,g=direct(u<<344,G);l,r=direct(u<<156,3**84)
    x,y,n=map(int,fixed.split());assert n==comb(156,6)
    s,t=norm(x,y)
    D=l*s;d=D*2**43;dmax=r*t*2**43
    K=sum(z*z for z,_ in v);Kmax=sum(z*z for _,z in v)
    W=sum(z**4 for z,_ in v);Wmax=sum(z**4 for _,z in v)
    X=K*f*f;Z=W*f**4;Xmax=Kmax*g*g;Zmax=Wmax*g**4
    H4=(f*D)**4*W/729
    assert (j==92 or H4>F(1,2**196)) and d>128
    B=charge(j)
    assert d**8*X>8*a/(9*nu)
    assert (d**4-1)*min(X/2,(max(z for z,_ in v)*f)**2)>B
    Pmax=max(Wmax**3,a*Wmax**2/K)/(3*nu**2)+2*nu*g**6/3
    low=A*eps*(d**4*Z-Pmax-B*Xmax)
    high=A*eps*dmax**4*Zmax
    Ymin=f**6*(3*nu**2*d**8*X/(4*a)-2*nu/3)-B*Xmax
    for name,pair in [('f1',(f,g)),('f2',(l,r)),('f3',(s,t)),('d',(d,dmax)),('K',(K,Kmax)),('W',(W,Wmax)),('X',(X,Xmax)),('Z*',(Z,Zmax)),('fee',(low,high))]:
        print(name,*map(float,pair))
    print('H/threshold lower',float(H4*2**196)**.25)
    print('Ymin/Y lower',float(Ymin/Y),'scaled',float(A*eps*Ymin))
    if j==96:
        assert F(69,10**17)<low<=high<F(70,10**17)
        assert Ymin>140000*Y
    else:
        assert j==92 and F(41,10**30)<low<=high<F(42,10**30)
    print("PASS")
