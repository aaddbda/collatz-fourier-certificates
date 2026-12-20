"""Integer bounds. The positive half of the folded spectrum is always used."""
from base import *
Ks=(0,13,27,81,162,243,324,360,363,364)
def key0(p,name,bins):
 k,x,y,u,v=p
 A,B=powers(p)
 return ((ord3(k),) if name.startswith("ord") else ())+((mag(A,bins),) if 'F' in name else ())+((mag(B,bins),) if 'H' in name else ())
def perm(ps):
 # A constructive lower bound in a relaxation with fixed marginal multisets.
 best=sum(map(dot,ps))
 for c,s in ((1,0),(0,1),(1,1),(1,-1)):
  left=sorted(ps,key=lambda p:c*p[1]+s*p[2])
  right=sorted(ps,key=lambda p:c*p[3]+s*p[4])
  best=max(best,sum(a[1]*b[3]+a[2]*b[4] for a,b in zip(left,right)))
 return best
def ab(p,up=False):
 a,b=powers(p);return (sqrtup if up else isqrt)(a*b)
def lower_str(q,t):
 n=q*10**6//t
 return f"{n//10**6}.{n%10**6:06d}"
def order(ps,how):
 if how=='k':return ps
 def score(p):
  a,b=powers(p)
  return (-(a*b if how=='product' else a),p[0])
 return sorted(ps,key=score)
def variants():
 yield 'all',0
 yield 'ord',0
 for n in [1,2,4,8]:
  for a in ('F','H','FH','ordF','ordFH'):yield a,n
def main():
 ref={(int(z['i']),int(z['pairs'])):z for z in read('ref/truncation.tsv')}
 out=[];loss=[];limits=[]
 for i,r,ps in rows0():
  T=int(r['T']);assert fmt(cash(r,T))==r['conv_hi']
  for method in ('k','F','product','oracle'):
   v=order(ps,method) if method!='oracle' else sorted(ps,key=lambda p:-(ab(p)-dot(p)))
   gaps=[2*(ab(p)-dot(p)) for p in v]
   assert min(gaps)>=0
   pref=[sum(gaps[m:]) for m in range(365)]
   for num,den in ((5,100),(1,100),(1,1000)):
    min_K=next(k for k,g in enumerate(pref) if g*den<=T*num)
    limits.append(dict(i=i,order=method,extra_permille=1000*num//den,min_K=min_K,prev_loss_lb=lower_str(T+pref[min_K-1],T) if min_K else '-'))
   if method=='oracle':continue
   for k in Ks:
    exact=sum(map(dot,v[:k]));tail=v[k:]
    C=pack(tail);raw=total(r,exact)+sqrtup(4*C[-2]*C[-1])
    ma=total(r,exact+sum(ab(p,True) for p in tail))
    assert T+pref[k]<=ma<=raw+2*len(tail)
    if method=='k':
     z=ref.pop((i,k));assert (ratio(raw,T),fmt(cash(r,raw)))==(z['ratio'],z['bound'])
    loss.append(dict(i=i,order=method,K=k,old_CS=ratio(raw,T),modulus_lb=lower_str(T+pref[k],T),modulus_hi=ratio(ma,T),old_cash=fmt(cash(r,raw))))
    for name,n in variants():
     G=group(tail,lambda p:key0(p,name,n))
     cs=cen=lo=single=0
     for g in G.values():
      z=pack(g);h=price(z);b=sqrtup(z[-2]*z[-1])
      assert sum(map(dot,g))<=h<=b
      single+=len(g)==1;cs+=b;cen+=h
      if method=='k':
       p=perm(g);assert p<=h;lo+=p
     u=total(r,exact+cen);a=total(r,exact+cs)
     assert T<=u<=a and ma<=a+2*len(tail)
     # Floor lower bound applies to every uncentered magnitude-only CS.
     assert a>=T+pref[k]
     out.append(dict(i=i,order=method,K=k,scheme=name,bins=n,groups=len(G),single=single,exposed=k+single,terms=k+len(G),plain=ratio(a,T),center=ratio(u,T),permuted_lb=lower_str(total(r,exact+lo),T) if method=='k' else '-',upper=fmt(cash(r,u)),U=u))
 assert not ref
 save('grouped.tsv',out);save('loss.tsv',loss);save('limits.tsv',limits)
 print('PASS',len(out),'bounds and',len(loss),'controls, all natural cutoffs checked')
if __name__=='__main__':main()
