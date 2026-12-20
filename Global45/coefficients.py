"""Exact cyclic convolution by multiplying packed signed coefficients."""
from shared import *
def conv(a,b,width=44):
 # 352 bits per product slot unless specified.
 assert len(a)==len(b)==N
 base=1<<(8*width);half=base//2
 assert 2*N*max(map(abs,a))*max(map(abs,b))<base
 def enc(p):
  carry=0;out=[]
  for v in p:
   carry,r=divmod(v+carry,base);out.append(r.to_bytes(width,'little'))
  return int.from_bytes(b''.join(out),'little')+carry*(base**N)
 # Linear product plus a half-base offset in each slot makes all digits nonnegative.
 offset=int.from_bytes((half.to_bytes(width,'little'))*(2*N),'little')
 data=(enc(a)*enc(b)+offset).to_bytes(2*N*width,'little')
 v=[int.from_bytes(data[i:i+width],'little')-half for i in range(0,len(data),width)]
 assert v[-1]==0
 return [v[i]+v[i+N] for i in range(N)]
def mul(a,b):
 x,y=a;z,w=b
 p=conv(x,z);q=conv(y,w);s=conv([i+j for i,j in zip(x,y)],[i+j for i,j in zip(z,w)])
 return ([i-j for i,j in zip(p,q)],[i-j-k for i,j,k in zip(s,p,q)])
def sq(a):
 x,y=a
 return mul(a,([x[-i] for i in range(N)],[-y[-i] for i in range(N)]))
def load(f):
 v=f.read(32*N);assert len(v)==32*N
 t=[int.from_bytes(v[k:k+16],'little',signed=True) for k in range(0,len(v),16)]
 return t[::2],t[1::2]
def l2(a):return sum(x*x for r in a for x in r)
def coeff(b,ls):
 # b: Fourier coefficients of the squared magnitude of g (before /1458^2).
 # ls: stripped first-block autocorrelations. The phase for a given lag cancels.
 F=sq(b);H0=[[0]*N for _ in range(2)];total=0
 for w,c in zip(weights,ls,strict=True):
  total+=w*l2(mul(b,c))
  h=sq(c)
  for u,v in zip(H0,h):
   for i in range(N):u[i]+=w*v[i]
 for p,q in (F,H0):
  assert all(p[i]==p[-i] and q[i]==-q[-i] for i in range(N))
 X=[sum(i*j for i,j in zip(a,b)) for a,b in zip(zip(*F),zip(*H0))]
 assert total==sum(X)>0
 return total,F,H0
denF=1458**4;denH=DEN*H**4
# T = N sum_m |A*B|^2 / (denH denF). Minkowski in both arguments.
def bound(s,f,h,up):
 a=qroot(N*s,denF*denH)
 e=210*(qroot(N*h,denH)+1)+240*(qroot(N*f,denF)+1)+210*240*(qroot(N)+1)
 return ((a+1+e)**4+(1<<128)-1)>>128 if up else max(0,a-e)**4>>128
def prefix(F,G,n):
 k=[0]+[i for j in range(1,n+1) for i in (j,-j)]
 dot=sum(a[i]*b[i] for i in k for a,b in zip(F,G))
 def remain(V):return l2(V)-sum(a[i]**2 for i in k for a in V)
 p=remain(F)*remain(G);r=isqrt(p)
 return dot+r+(r*r<p)
def main():
 cls=read('class_sums.tsv');out=[];loss=[]
 data=list(map(int,open('input/test_indices.txt')));hits={r['x']:r for r in read('input/hits.tsv')}
 with open('work/conv.bin','rb') as f:
  for i in data:
   row=cls[i];d,j=int(row['d']),int(row['j']);w=factor(j,d)
   assert edge(hits[row['x']],f.read(16))==d
   b=load(f);ls=[load(f) for _ in range(14)]
   s,F,h=coeff(b,ls);fg=F[0][0];hg=h[0][0]
   assert fg==l2(b) and hg==sum(v*l2(z) for v,z in zip(weights,ls))
   L=bound(s,fg,hg,False);U=bound(s,fg,hg,True)
   l=en(int(row['L']),int(row['Ylo']),False);u=en(int(row['Z']),int(row['A']),True)
   assert max(l,L)<=min(U,u),(i,fmt(w*L),fmt(w*U),fmt(w*l),fmt(w*u))
   out.append(dict(i=i,j=j,x=row['x'],d=d,T=s,F0=fg,H0=hg,conv_lo=fmt(w*L,False),conv_hi=fmt(w*U),fft_lo=fmt(w*l,False),fft_hi=fmt(w*u)))
   for n in (0,13,27,81,162,243,324,360,363,364):
    r=prefix(F,h,n);assert r>=s and (n!=364 or r==s)
    loss.append(dict(i=i,pairs=n,ratio=ratio(r,s),bound=fmt(w*bound(r,fg,hg,True))))
   print('PASS conv',i,out[-1]['conv_hi'],flush=True)
  assert not f.read(1)
 save('convolution.tsv',out);save('truncation.tsv',loss)
if __name__=='__main__':main()
