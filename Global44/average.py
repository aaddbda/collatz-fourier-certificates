from shared import *
from itertools import groupby
def stats(pairs):
 n=len(pairs);a,b=zip(*pairs)
 A=sum(a);B=sum(b);AA=sum(x*x for x in a);BB=sum(x*x for x in b)
 Z=sum(x*y for x,y in pairs);R=sum(x*y for x,y in zip(sorted(a),sorted(b)))
 C=(A*B+isqrt((n*AA-A*A)*(n*BB-B*B))+n)//n
 assert Z<=R<=C
 return dict(n=n,A=A,B=B,AA=AA,BB=BB,Z=Z,mean=A*B//n,sorted=R,cauchy=C)
def main():
 classes=[];by=defaultdict(list);levels=defaultdict(list);peak=[]
 for i,x,j,d,t in rows():
  c=stats([(a,h) for l,a,h,b in t]);Ylo=sum(l for l,a,h,b in t);L=sum(l*h for l,a,h,b in t)
  c.update(Ylo=Ylo,L=L,zero=sum(a*b for l,a,h,b in t))
  classes.append(dict(i=i,x=x,j=j,d=d,**c))
  by[j,d].extend(t)
  if x==focus[0]:
   l,a,h,b=t[focus[1]]
   peak.append(dict(j=j,d=d,x=x,v=focus[1],ylo=l,yhi=a,h=h,z=b,lo=fmt(factor(j,d)*en(l*h,l,0),False),hi=fmt(factor(j,d)*en(a*h,a,1))))
 save('class_sums.tsv',classes);save('peak.tsv',peak)
 for r in classes:
  j,d=r['j'],r['d']
  levels['class',j,d].append(r)
 for (j,d),t in by.items():
  levels['bin',j,d].append(stats([(a,h) for l,a,h,b in t]))
 # Merge d^4 with f^4. Keep the shared weight in the Y error.
 for j in [94,95,96]:
  levels['conductor',j,1].append(stats([(a*d**4,h) for (jj,d),t in by.items() if j==jj for l,a,h,b in t]))
 raw=[];result=[]
 for (name,j,d),rs in levels.items():
  val={k:sum(r[k] for r in rs) for k in ('n','A','Z','mean','sorted','cauchy')}
  Y=val['A']
  raw.append(dict(method=name,j=j,d=d,**val))
  for k in ['Z','mean','sorted','cauchy']:
   result.append(dict(method=name,j=j,d=d,kind=k,amount=factor(j,d)*en(val[k],Y,True)))
 save('group_sums.tsv',raw)
 out=[]
 for name in ('class','bin','conductor'):
  for scope in ('94','95','96','all'):
   a=Counter()
   for t in result:
    if name==t['method'] and scope in (str(t['j']),'all'):a[t['kind']]+=t['amount']
   out.append(dict(method=name,scope=scope,paired=fmt(a['Z']),uncoupled_diagnostic=fmt(a['mean']),rearrangement=fmt(a['sorted']),cauchy=fmt(a['cauchy']),reorder_ratio=ratio(a['sorted'],a['Z']),cauchy_ratio=ratio(a['cauchy'],a['Z'])))
 save('averages.tsv',out)
 print('PASS averages',len(classes),len(by))
if __name__=='__main__':main()
