"""Exact finite tests for the integral moment bound and the six signed columns."""
from itertools import product,combinations
from pathlib import Path
from random import Random
from subprocess import run
import sys

def energy(z):
    # All components below 2^20, including intermediate products and sums.
    return int(z.real*z.real + z.imag*z.imag)

def auto(v,k):
    return sum(x.conjugate()*v[(i+k)%len(v)] for i,x in enumerate(v))

def check():
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    for v in product(range(8),repeat=5):
        A=sum(v)
        V=sum(x*x for x in v)
        C=sum(x**3 for x in v)
        assert 4900*V**3 <= (29*A*V+41*C)**2
    print('PASS 32768 moment vectors')
    rng=Random(122271)
    for m in (1,3,9,27):
        for _ in range(8):
            x=[complex(rng.randrange(-4,5),rng.randrange(-4,5)) if k%3 else 0j for k in range(9*m)]
            columns=[x[j::9] for j in (1,4,7,2,5,8)]
            for k in range(m):
                assert auto(x,9*k)==sum(auto(col,k) for col in columns)
                t=0j
                for j in (0,3):
                    a,b,c=columns[j:j+3]
                    for i in range(m):
                        t+=b[(i+k)%m]*a[i].conjugate()
                        t+=c[(i+k)%m]*b[i].conjugate()
                        t+=a[(i+k+1)%m]*c[i].conjugate()
                assert t==auto(x,9*k+3)==auto(x,-9*k-3).conjugate()
            for w in (1,-1,1j,-1j):
                u=[col[0] for col in columns]
                v=[u[1],u[2],w*u[0],u[4],u[5],w*u[3]]
                g=sum(energy(z) for z in u)
                c=sum(a.conjugate()*b for a,b in zip(u,v))
                loss=sum(energy(u[i]*v[j]-u[j]*v[i]) for i,j in combinations(range(6),2))
                assert g*g-energy(c)==loss
    print('PASS 32 Gaussian integer models, including wrap and 128 minor identities')
    if '--lean' in sys.argv:
        for p in sorted(Path(__file__).parent.glob('*.lean')):
            run(['lean','-j2','-DwarningAsError=true',p.name],cwd=p.parent,check=True)
            print('PASS',p.name)

if __name__=='__main__':check()
