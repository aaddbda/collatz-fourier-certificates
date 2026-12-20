"""Overlapping signed sums: quantize only F. Two residual bounds require only H0."""
from base import *
from peak_spectral import table

def split(R):
 M=max(map(abs,R));d=(2*M+1)//3
 bits=[(x>0)-(x<0) if 2*abs(x)>d else 0 for x in R]
 rem=[x-d*b for x,b in zip(R,bits)]
 assert max(map(abs,rem))<=(M+2)//3
 return d,bits,rem

def uniform(R):
 # Max of residual polynomial on the 729th roots (omitting factor 2).
 e=3*sum(map(abs,R));root=table()
 v=list(zip(R[::2],R[1::2]))
 return divup(e+max(sum(a*root[k*t%N][0]-b*root[k*t%N][1] for k,(a,b) in enumerate(v,1)) for t in range(N)),S)

def main():
 out=[];parts=[]
 for i,r,ps in rows0():
  T=int(r['T']);h=int(r['H0'])
  R=[z for _,x,y,u,v in ps for z in (x,y)]
  H=[z for _,x,y,u,v in ps for z in (u,v)]
  E=sum(z*z for z in H)
  assert all(powers(p)[1]<=h*h for p in ps)
  acc=0;reads=0
  for b in range(1,16):
   d,mask,R=split(R)
   signed=sum(a*z for a,z in zip(mask,H))
   acc+=d*signed
   count=sum(map(abs,mask));reads+=count
   parts.append(dict(i=i,b=b,step=d,terms=count,signed=signed,mask=''.join('0+-'[a] for a in mask)))
   residual=sum(a*z for a,z in zip(R,H))
   assert total(r,acc+residual)==T
   e=sum(a*a for a in R)
   L1=sum(sqrtup(a*a+b*b) for a,b in zip(R[::2],R[1::2]))
   p=uniform(R)
   a=total(r,acc+sqrtup(E*e));b0=total(r,acc+L1*h);c=total(r,acc+p*h)
   assert min(a,b0,c)>=T
   out.append(dict(i=i,levels=b,terms=reads,with_energy=ratio(a,T),L1=ratio(b0,T),positive=ratio(c,T),cost_energy=fmt(cash(r,a)),cost_L1=fmt(cash(r,b0)),cost_positive=fmt(cash(r,c)),Ua=a,Ub=b0,Uc=c,residual_max=p))
 save('masks.tsv',parts);save('signed.tsv',out)
 print('PASS',len(parts),'signed sums and',len(out)*3,'residual bounds')
if __name__=='__main__':main()
