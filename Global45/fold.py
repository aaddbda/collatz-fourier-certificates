"""One-sided, signed folding into the first octant. No paired signs in keys."""
from study import *
def octant(p):
 k,x,y,u,v=p
 if x<0:x,u=-x,-u
 if y<0:y,v=-y,-v
 if x<y:x,y,u,v=y,x,v,u
 return k,x,y,u,v
def main():
 out=[]
 for i,r,ps in rows0():
  T=int(r['T'])
  for how in ('k','F'):
   for k in (0,81,243,324):
    v=order(ps,how);tail=list(map(octant,v[k:]));prefix0=sum(map(dot,v[:k]))
    assert sum(map(dot,tail))==T//2-int(r['F0'])*int(r['H0'])//2-prefix0
    for withord in (0,1):
     for b in (1,2,4,8,16,32):
      for s in (0,1,2,4,8,16,32):
       def key(p):
        m=key0(p,'ordF' if withord else 'F',b)
        return m+(min(s-1,p[2]*s//max(p[1],1)) if s else 0,)
       # If s=0 omit folds, record simple magnitude grouping.
       g,n,_,p=calc(tail if s else v[k:],key)
       U=total(r,p+prefix0)
       assert U>=T
       out.append(dict(i=i,order=how,K=k,ord=withord,bins=b,sectors=s,groups=g,single=n,exposed=k+n,terms=k+g,ratio=ratio(U,T),upper=fmt(cash(r,U)),U=U))
 save('folded.tsv',out)
 print('PASS',len(out),'one-sided fold bounds')
if __name__=='__main__':main()
