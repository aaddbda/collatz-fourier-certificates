import olddp as old
from shared import *
def main():
 old.table=[[old.phase(b,256**(k+1)) for b in range(256)] for k in range(6)]
 x,t=focus;h=old.calc(x,t)
 z=read('ref/rebuilt.tsv')[0];assert int(z['x'])==x and int(z['v'])==t
 # Directly reconstruct second-block evaluation and t-index mapping in integer arithmetic.
 def second():
  # Standard first-class data but with shift 344, modulus 3^90.
  data=[{} for _ in range(7)];data[0][0]=(1,S,0)
  for y in range(188):
   for k in range(min(y+1,6),0,-1):
    w=old.unit((x*3**(6-k))<<(344+y),3**90)
    for i,(n,a,b) in data[k-1].items():
     j=(3*i+2**y)%3**(k+1);m,c,d=data[k].get(j,(0,0,0))
     r,s=old.mult((a,b),w);data[k][j]=m+n,c+r,d+s
  v=[[0,0] for _ in range(729)]
  for i,(n,a,b) in data[6].items():
   v[i%729][0]+=old.trunc(a,n);v[i%729][1]+=old.trunc(b,n)
  re=im=0
  for i,y in enumerate(v):
   a,b=old.mult(y,old.phase(i*t*pow(2,344,729),729));re+=a;im+=b
  return old.trunc(re,1458),old.trunc(im,1458)
 amp=second();m=norm(amp);assert m==int(z['z'])
 peaks=[]
 for k in range(41):
  a=b=0
  for i,(X,Y) in enumerate(h):
   r,s=h[(i+9*k)%729];a+=X*r+Y*s;b+=X*s-Y*r
  assert a*a+b*b==int(z['a'+str(k)])
  peaks.append((a,b))
 r=read('peak.tsv')[0];assert (int(r['x']),int(r['v']))==focus and r['d']=='40960'
 h0=sum(w*(a*a+b*b) for w,(a,b) in zip(weights,peaks))
 L=en((m-450)**4*h0,(m-450)**4,False,600);U=en((m+451)**4*h0,(m+451)**4,True,600)
 l=en(int(r['ylo'])*int(r['h']),int(r['ylo']),False)
 u=en(int(r['yhi'])*int(r['h']),int(r['yhi']),True)
 assert max(l,L)<=min(U,u)
 fac=factor(96,40960)
 result=dict(x=x,t=t,re=amp[0],im=amp[1],old_lo=fmt(L*fac,False),old_hi=fmt(U*fac),new_lo=fmt(l*fac,False),new_hi=fmt(u*fac))
 if Path('work/class.bin').is_file():
  i=next(i for i,line in enumerate(open('input/groups.tsv')) if int(line.split()[0])==x)
  with open('work/class.bin','rb') as f:
   start=i*(730*16+729*448)
   f.seek(start+(t+1)*16);assert struct.unpack('<qq',f.read(16))==amp
   f.seek(start+730*16+t*448);raw=f.read(448)
   for k,(a,b) in enumerate(peaks[:14]):
    A,B=[int.from_bytes(raw[q:q+16],'little',signed=True) for q in (32*k,32*k+16)]
    # norm difference <= 920*(2 ||z_old|| +920)*2916
    assert (a-A)**2+(b-B)**2<=(920*(2*(isqrt(peaks[0][0]//2916)+1)+920)*2916)**2
 save('peakcheck.tsv',[result]);print(result)
if __name__=='__main__':main()
