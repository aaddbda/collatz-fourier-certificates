"""Generate two families of integer signed sums independently of conv.bin."""
from base import *
from peak_spectral import table
import multiprocessing as mp
import os
LEVELS=18
def setup():
 global transform
 t=table()
 transform=[(tuple(t[k*v%N][0] for v in range(N)),tuple(-t[k*v%N][1] for v in range(N))) for k in range(1,365)]
def digits(X,Y,C):
 D=S*C
 residual=[max(-D,min(D,z)) for z in X]
 for b in range(1,LEVELS+1):
  val=0;cnt=0
  for j,z in enumerate(residual):
   z*=3
   if z>D:
    val+=Y[j];cnt+=1;z-=2*D
   elif z< -D:
    val-=Y[j];cnt+=1;z+=2*D
   residual[j]=z
  assert max(map(abs,residual))<=D
  yield val,cnt
def compute(item):
 i,j,d,a,h,C=item
 A=sum(a);B=sum(h);Z=sum(x*y for x,y in zip(a,h))
 def dft(arr):
  return [sum(map(int.__mul__,arr,col)) for pair in transform for col in pair]
 X=dft(a);Y=dft(h)
 assert abs((N*Z-A*B)*S*S-2*sum(x*y for x,y in zip(X,Y)))<=728*(6*S+9)*A*B
 out=[]
 for mode,c in [('normalized',A),('shared',C)]:
  p=0
  for b,(v,n) in enumerate(digits(X,Y,c),1):
   p=3*p+v
   r=S*3**b
   assert abs((N*Z-A*B)*r-4*c*p)<=1030*(S+6*3**b)*c*B
   out.append(dict(i=i,mode=mode,b=b,members=n,value=v))
 return out
def data():
 R=read('ref/class_sums.tsv');maxima=Counter()
 for r in R:
  k=int(r['j']),int(r['d']);maxima[k]=max(maxima[k],int(r['A']))
 assert len(R)==670 and len(maxima)==20
 for (i,x,j,d,p),r in zip(rows(),R,strict=True):
  a=tuple(y for _,y,_,_ in p);h=tuple(z for _,_,z,_ in p)
  assert (i,x,j,d,sum(a),sum(h),sum(x*y for x,y in zip(a,h)))==tuple(int(r[k]) for k in ['i','x','j','d','A','B','Z'])
  assert sum(z*z for z in h)==int(r['BB'])
  yield i,j,d,a,h,maxima[j,d]
def main():
 out=[]
 with mp.Pool(int(os.getenv('JOBS','10')),initializer=setup) as pool:
  for z in pool.imap(compute,data(),chunksize=3):out.extend(z)
 assert len(out)==670*LEVELS*2
 save('panel_sums.tsv',out);print('PASS',len(out),'signed sums for the full regular sample')
if __name__=='__main__':main()
