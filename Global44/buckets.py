from shared import *
def end(idx,n):
 # ceil(2^((idx+1)/n))-1, last possible integer in the bin
 k,q=divmod(idx+1,n)
 if q==0:return (1<<k)-1
 u=1<<(n*k+q)
 while n>1:u=isqrt(u);n//=2
 return u
def predict(groups,split):
 totals=Counter()
 for (j,edge,b),stats in groups.items():
  n,A,B,C,D,M,Z=stats
  assert n and n*C>=A*A and n*D>=B*B
  u=(A*B+isqrt((n*C-A*A)*(n*D-B*B))+n)//n
  assert Z<=min(u,M*B)
  totals[j,edge,'Y']+=A
  totals[j,edge,'Z']+=Z
  upper=end(b,split)**4
  assert M<=upper
  totals[j,edge,'edge']+=upper*B
  totals[j,edge,'max']+=M*B
  totals[j,edge,'cov']+=u
 out={}
 for key in ['Z','max','cov','edge']:
  out[key]=sum(factor(j,e)*en(x,totals[j,e,'Y'],1) for (j,e,k),x in totals.items() if k==key)
 return out
def main():
 from math import isqrt
 # integer bin floor(log2(F) * 256), with F=floor(|Sg|)+451
 tables=[1<<96]
 step=2<<96
 for _ in range(8):step=isqrt(step<<96)
 for i in range(1,256):tables.append(tables[-1]*step>>96)
 from bisect import bisect_right
 by=defaultdict(dict);L=(1,2,4,8,16,32,64,128,256)
 for i,x,j,d,t in rows():
  for _,a,h,b in t:
   u=root(a);assert u**4==a
   k=u.bit_length()-1;v=bisect_right(tables,u<<(96-k))-1
   assert 0<=v<=255
   idx=256*k+v
   assert (u**256).bit_length()-1==idx
   for split in L:
    z=by[split].setdefault((j,d,idx*split//256),[0]*7)
    z[0]+=1;z[1]+=a;z[2]+=h;z[3]+=a*a;z[4]+=h*h;z[5]=max(z[5],a);z[6]+=a*h
 out=[]
 for n,a in by.items():
  c=predict(a,n)
  if n in (64,256):
   save(f'cells{n}.tsv',[dict(j=j,d=d,cell=i,n=vals[0],A=vals[1],B=vals[2],M=vals[5]) for (j,d,i),vals in sorted(a.items())])
  out.append(dict(subdivisions=n,buckets=len(a),same=fmt(c['Z']),maximum=fmt(c['max']),covariance=fmt(c['cov']),fixed=fmt(c['edge'])))
 save('conditioning.tsv',out)
 print('PASS conditioning',out[-1])
if __name__=='__main__':main()
