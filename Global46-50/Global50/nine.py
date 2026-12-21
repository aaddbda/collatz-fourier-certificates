"""On a nine-element parent keep only h=0,3 after multiplying the pair of spectra."""
from project import *
from plan9 import nodes,L
from sums import interval,den
def fourier9(i):
 b,h,g,digest=spectra(i,9)
 tau,_=spectrum(h);sig,_=spectrum(g)
 z=[]
 for u in range(5):
  p=q=0
  for j,(x,y) in enumerate(b):
   v,w=tau[(u*N-j)%(9*N)]
   p+=x*v-y*w;q+=x*w+y*v
  z.append((p,q))
 assert z[0][1]==0
 z.extend([(x,-y) for x,y in z[1:][::-1]])
 ret=dict(i=i,digest=digest)
 for key,t in [('I',[(1,0)]+[(0,0)]*8),('B',b[::N]),('F',tau[::N]),('Y',z),('Q',sig)]:
  assert len(t)==9 and all(t[u]==(t[-u][0],-t[-u][1]) for u in range(9))
  # Fourier series of the squared function. Only 0,3,6 can survive a full child.
  a,c=square(*map(list,zip(*t)))
  assert a[0]>0 and c[0]==0 and a[3]==a[6] and c[6]==-c[3]
  ret[key+'0']=a[0];ret[key+'r']=a[3];ret[key+'i']=c[3]
  ret['s'+key+'0']=t[0][0];ret['s'+key+'r'],ret['s'+key+'i']=t[3]
 return ret
prec=1<<128
s3=isqrt(3*prec**2)
def moment(z,kind,mask,up):
 # e3(1)=-1/2+i sqrt(3)/2. Integral enclosure by one outward rounding.
 a,x,y=[int(z[kind+t]) for t in ('0','r','i')]
 u=[int(k in mask) for k in range(3)]
 m=a*len(mask)+x*(2*u[0]-u[1]-u[2]);r=y*(u[2]-u[1])
 value=m*prec+r*(s3+int((r>0)==up))
 assert value>0
 return 3*value*(1 if kind=='Q' else N*N),prec*den[kind]**2
def firstsum(z,mask):
 # Linear, not quadratic, Fourier coefficients at h=0,3.
 v=[]
 for k in 'IBFY':
  a,x,y=[int(z['s'+k+t]) for t in ('0','r','i')]
  u=[int(t in mask) for t in range(3)]
  r=y*(u[2]-u[1])
  m=(a*len(mask)+x*(2*u[0]-u[1]-u[2]))*prec+r*(s3+int(r>0))
  assert m>0
  v.append((3*N*m,prec*den[k]))
 return interval(v,[320,450],4)[1]
def bounds(z,mask,w,g):
 out={}
 for up,k in enumerate('lu'):
  out['q'+k]=interval([(3*len(mask),1),moment(z,'Q',mask,up)],[450],8,w,g)[up]
  out['y'+k]=interval([moment(z,i,mask,up if i=='Y' else 1) for i in 'IBFY'],[320,450],8)[up]
 return out
def build():
 ids=[int(rs[0]['i']) for c,rs in nodes() if len(rs)>1]
 assert len(ids)==56
 def stream():
  for i in ids:
   f=Path('work/nine/z%d.bin'%i)
   if 'stream' in sys.argv:
    while not f.exists() or f.stat().st_size!=16*(6*N*9+9):sleep(1)
   yield i
 with get_context('fork').Pool(3) as pool:
  out=[]
  for r in pool.imap(fourier9,stream()):
   out.append(r)
   if len(out)%8==0:print('nine projected',len(out),flush=True)
 save('nine.tsv',out)
if __name__=='__main__':build()
