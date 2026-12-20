import ctypes as c,sys,resource,os
from time import perf_counter
from random import Random
q=3**78;N=3**9;step=q//N
def pack(x):return ((x<<248)//q).to_bytes(32,'little')
def base(j):
    r=Random(3200+j);g=3**(96-j)
    while True:
        a=r.randrange(step//g)
        if a%3:return a*g
if __name__=='__main__':
    lib=c.CDLL(sys.argv[1]+'/last.so')
    hist=(c.c_int*4096)()
    begin=perf_counter()
    lib.setup(hist)
    assert {i:n for i,n in enumerate(hist) if n}=={i:n for i,n in (map(int,l.split()) for l in open('hist.tsv')) if n}
    print('setup',perf_counter()-begin,flush=True)
    for j in map(int,sys.argv[2:]):
        a=base(abs(j)) if j>0 else 3**(96+j)
        v=(c.c_double*N)()
        t=perf_counter();lib.last(pack(a),v)
        with open(sys.argv[1]+f'/p{j}.bin','wb') as f:f.write(v)
        print(j,a,max(v),sum(x>1e-5 for x in v),round(perf_counter()-t,3),resource.getrusage(0).ru_maxrss,flush=True)
