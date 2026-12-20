from shared import *
def charge(n,a,b,aa,bb):
 return (a*b+isqrt((n*aa-a*a)*(n*bb-b*b))+n)//n
def test():
 opts=['base','mean','cov_pos','mean_min','diag+max','diag+sorted','diag+cauchy']
 cuts=[1,3,9,27,81,162,243,324,486]
 for n in cuts:opts.extend(['f'+str(n),'zero'+str(n)])
 totals=defaultdict(Counter);isolate=defaultdict(Counter)
 for i,x,j,d,t in rows():
  target=totals[j,d];target['Y']+=sum(r[1] for r in t)
  prepared=[(a,h,b) for _,a,h,b in t]
  n=729;Y=sum(a for a,h,b in prepared)
  Z=sum(a*h for a,h,b in prepared);P=sum(h for a,h,b in prepared)
  target['base']+=Z;target['mean']+=(Y*P+n-1)//n
  target['cov_pos']+=max(Z,(Y*P+n-1)//n)
  target['mean_min']+=min(Z,(Y*P+n-1)//n)
  target['under']+=Z*n>Y*P
  target['count']+=1
  diag=sum(14*a*b for a,h,b in prepared)
  target['diag+max']+=diag+182*sum(a*b for a,h,b in prepared)
  X=[a for a,h,b in prepared];R=[h-14*b for a,h,b in prepared]
  target['diag+sorted']+=diag+sum(a*b for a,b in zip(sorted(X),sorted(R)))
  target['diag+cauchy']+=diag+charge(n,Y,sum(R),sum(a*a for a in X),sum(b*b for b in R))
  for tag in ('f','zero'):
   data=sorted(prepared,key=(lambda w:-w[0]) if tag=='f' else (lambda w:-w[0]*w[2]))
   C=sum(a*a for a,h,b in data);D=sum(h*h for a,h,b in data)
   u=Y;v=P;known=0
   for k,(a,h,b) in enumerate(data[:cuts[-1]],1):
    known+=a*h;C-=a*a;D-=h*h;u-=a;v-=h
    if k in cuts:target[tag+str(k)]+=known+charge(729-k,u,v,C,D)
  if x==focus[0]:
   for tag,vals in [('all',t),('rest',[p for m,p in enumerate(t) if m!=focus[1]]),('peak',[t[focus[1]]])]:
    a=sum(p[1] for p in vals);b=sum(p[2] for p in vals);z=sum(p[1]*p[2] for p in vals)
    isolate[tag]=dict(scope=tag,paid=fmt(factor(j,d)*en(z,a,1)),mean=fmt(factor(j,d)*en((a*b)//len(vals),a,1)),n=len(vals))
 out=[]
 for label in opts:
  value=sum(factor(j,d)*en(r[label],r['Y'],True) for (j,d),r in totals.items())
  out.append(dict(method=label,amount=fmt(value),under=sum(r['under'] for r in totals.values()),classes=sum(r['count'] for r in totals.values())))
 save('retained.tsv',out);save('focus.tsv',list(isolate.values()))
if __name__=='__main__':test()
