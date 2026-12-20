"""Recompute the first ten signed contractions from L directly, never forming H."""
from base import *
def quadratic(m,l):
 x,y=m;a,b=l
 # Use four separate real cyclic convolutions with tighter slots.
 r=conv(x,a,20);s=conv(y,b,20);t=conv(x,b,20);u=conv(y,a,20)
 return sum((i-j)*c+(k+h)*d for i,j,k,h,c,d in zip(r,s,t,u,a,b))
def main():
 raw=read('masks.tsv');out=[]
 with open('ref/conv.bin','rb') as f:
  for i in map(int,open('input/test_indices.txt')):
   assert len(f.read(16))==16
   load(f);ls=[load(f) for _ in range(14)]
   for row in raw:
    b=int(row['b'])
    if int(row['i'])!=i or b>10:continue
    m=[{'0':0,'+':1,'-':-1}[z] for z in row['mask']]
    assert len(m)==728
    z=([0]+m[::2]+[0]*364,[0]+m[1::2]+[0]*364)
    v=sum(w*quadratic(z,l) for w,l in zip(weights,ls))
    assert v==int(row['signed'])
    out.append(dict(i=i,b=b,value=v))
  assert not f.read(1) and len(out)==50
 save('quadratic.tsv',out)
 print('PASS 50 direct quadratic forms, 14 lags each')
if __name__=='__main__':main()
