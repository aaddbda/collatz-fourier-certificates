from roll import roots,N,Q
from panels import base,step
shifts=[532,344,156,0]
allj=[68,74,80,86,92,96,-96]
def triggers(i,u,q,look):
    x=u%q
    for e in range(N[i]-1):
        if x in look:return 'V'
        x=x*2%q
    for h in range(1,N[i]):
        t=2**h-1;g=1
        while t%3==0:t//=3;g*=3
        w=q//g
        x=((u*t)<<shifts[i])%w
        for e in range(N[i]-h):
            if min(x,w-x)<=2**36:return 'X'
            x=2*x%w
    return '-'
def special():
    b={5}
    for i,x in map(str.split,open('bases.tsv')):
        if int(i)<2:b.add(int(x))
    for name in ('scale','offset'):b.update(int(r.split()[-1]) for r in open(name+'.tsv'))
    b.update(3**(96-j)*pow(2,-t,3**j) for j in range(35,97) for t in shifts)
    return b|{-x for x in b}
if __name__=='__main__':
    for j in allj:
        a=base(j) if j>0 else 1
        print(j,'special',sum((a-x)%step==0 for x in special()))
    for i in range(4):
        v={x%step for x in roots(i)}
        print(i,len(v),*[triggers(i,base(j) if j>0 else 1,step,v) for j in allj])
