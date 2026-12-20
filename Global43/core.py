from settle import *
N=81
DEN=N*2916**2
def idx(k):return min(k%81,-k%81)
def factor(j,d):return mass(j)*(d<<80)**4
def key(r):return int(r['j']),int(r['right'])
def ledger(n=40,step=1):
 out={}
 for r in read(f'ledger{n}_{step}.tsv'):
  t=key(r);assert t not in out
  out[t]=[(int(r['Y_'+s]),{idx(i*step):int(r[f'a{i}_{s}']) for i in range(n+1)}) for s in ('lo','hi')]
 return out
def weighted(m,step=1):
 # m nonzero lags, m+1 terms in the kernel.
 b=m+1;d=Counter({0:81*b})
 for i in range(1,b):d[idx(i*step)]+=162*(b-i)
 return d,b*b
def full():return {k:1 if k==0 else 2 for k in range(41)},1
def diag():return {0:1},1
def fee(rec,kernel,up=True):
 Y,A=rec[int(up)];d,n=kernel
 u=sum(a*A[k] for k,a in d.items())
 return enclose(u,DEN*n,Y,False,up)
def cost(records,kernel,up=True):
 return sum(factor(*g)*fee(row,kernel,up) for g,row in records.items())
def ratio(a,b,up=True):
 n,r=divmod(a*10**6,b);n+=int(up and r!=0)
 return f'{n//10**6}.{n%10**6:06d}'
def peak():
 r=read('special.tsv')[0];assert int(r['v'])==239
 return [(F**4,{k:int(r['a%d'%k])*F**4 for k in range(41)}) for F in [max(0,int(r['z'])-450),int(r['z'])+451]]
G=(96,40960)
def without(row,b):
 return [(y-z,{k:a[k]-c[k] for k in a}) for (y,a),(z,c) in zip(row,b)]
def check(ledger):
 refs={key(r):r for r in read('ref/moments81.tsv')}
 b={key(r):r for r in read('ref/bounds81.tsv')}
 assert len(refs)==len(ledger)==20
 for g,row in ledger.items():
  for up,(y,a) in enumerate(row):
   s=['lo','hi'][up]
   r=refs[g]
   assert y==int(r['Y_'+s]) and a[0]==int(r['zero_'+s])
   assert sum(a[k] for k in range(3,41,3))==int(r['s27_'+s])
   assert sum(a[k] for k in range(1,41) if k%3)==int(r['s81_'+s])
   assert fee(row,full(),up)==int(b[g]['P81_'+s])
   assert fee(row,diag(),up)==int(b[g]['zero81_'+s])
