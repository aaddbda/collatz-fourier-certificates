from core import *
from math import isqrt
def block(y,a,L,up):
 # Euclidean error on the vector of scaled correlations at a set of lags.
 e=1200*(root(y*a[0]*2916**2)+1)+360000*2916*(isqrt(y)+1)
 r=isqrt(sum(a[i] for i in L))
 v=isqrt(len(L)*e*e)+1
 return (2*(r+1+v)**2+DEN-1)//DEN if up else 2*max(0,r-v)**2//DEN
def report():
 allrows=ledger();check(allrows)
 p=peak();rest=without(allrows[G],p)
 no=dict(allrows);no[G]=rest
 scopes={str(j):{g:r for g,r in allrows.items() if g[0]==j} for j in (94,95,96)}
 scopes.update(all=allrows,peak={G:p},bin96={G:allrows[G]},bin_rest={G:rest},all_rest=no)
 for g,r in allrows.items():scopes['%d_%d'%g]={g:r}
 tables=[];lags=[]
 for name,rs in scopes.items():
  d0,d1,P0,P1=[cost(rs,k,side) for k in (diag(),full()) for side in (False,True)]
  Q0,Q1=[cost(rs,({0:3,**{i:6 for i in range(3,41,3)}},1),side) for side in (False,True)]
  # B27-B81 = sum_s E_s E_{s+27}.
  t=dict(scope=name,zero_lo=fmt(d0,False),zero_hi=fmt(d1),off_lo=fmt(P0-d1,False),off_hi=fmt(P1-d0),P81_lo=fmt(P0,False),P81_hi=fmt(P1),beta_lo=ratio(P0,d1,False),beta_hi=ratio(P1,d0),overlap_lo=fmt(Q0-P1,False),overlap_hi=fmt(Q1-P0),fejer13=fmt(cost(rs,weighted(13))))
  tables.append(t)
  for label,L in [(str(i),[i]) for i in range(1,41)]+[(f'ord{v}',[i for i in range(1,41) if i%3**v==0 and i%3**(v+1)]) for v in range(4)]:
   l,u=[sum(factor(*g)*block(*row[side],L,side) for g,row in rs.items()) for side in (0,1)]
   lags.append(dict(scope=name,k=label,lag=9*int(label) if label.isdigit() else '',count=len(L),lo=fmt(l,False),hi=fmt(u),share_lo=ratio(l,P1-d0,False),share_hi=ratio(u,P0-d1)))
 save('scope.tsv',tables);save('lags.tsv',lags)
 byJ=max(Q(cost(rs,full()),cost(rs,diag(),False)) for k,rs in scopes.items() if k in ('94','95','96'))
 print('common beta by j <=',ratio(byJ.numerator,byJ.denominator))
 assert cost(allrows,weighted(13))*unit<187105 and cost(allrows,weighted(12),False)*unit>187105
 assert cost({G:rest},full())<8*cost({G:rest},diag(),False)
 out=[]
 for m in range(1,41):
  vals=[(cost(allrows,weighted(m,t)),t) for t in range(1,41) if t%3]
  best,step=min(vals);target=vals[0][0]
  out.append(dict(count=m,plain=fmt(target),best_step=step,best=fmt(best),plain_pass=int(target*unit<=187105),best_pass=int(best*unit<=187105)))
 save('fejer.tsv',out)
if __name__=='__main__':report()
