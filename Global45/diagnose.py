from base import *
from ledger import fits
def main():
 requests=[r for r in read('requests.tsv') if r['mode']=='normalized']
 orders=read('orders.tsv');strata=read('strata.tsv');loss=[];out=[];eff=[]
 Z=read('bills.tsv')
 for b,r in enumerate(requests,1):
  t=[v for v in orders if int(v['b'])==b]
  s=[v for v in strata if int(v['b'])==b]
  p=int(r['p']);abs_p=int(r['abs_p'])
  assert p==sum(int(v['p']) for v in t)==sum(int(v['p']) for v in s)
  assert all(int(v['p'])==sum(int(z['p']) for z in s if z['ord']==v['ord']) for v in t)
  assert sum(int(v['abs_classes']) for v in t)>=abs_p>=abs(p)
  assert (abs_p+p)%2==0
  loss.append(dict(signed=p,level_pos=max(0,p),ord_pos=sum(max(0,int(v['p'])) for v in t),cell_pos=sum(max(0,int(v['p'])) for v in s),class_pos=(abs_p+p)//2,class_abs=abs_p,ord_abs=sum(abs(int(v['p'])) for v in t)))
  if b not in (12,13,14,18):continue
  Q,A=int(r['Q']),int(r['A'])
  for name in loss[0]:
   for k in range(b+1):
    u=sum((row['signed'] if j<=k else row[name])*3**(b-j) for j,row in enumerate(loss,1))
    cap=divup(Q*S*3**b+4*u+1030*(S+6*3**b)*Q,N*S*3**b)
    result=en(cap,A,True)
    if k==b or name=='signed':assert fmt(result)==Z[b-1]['upper1']
    out.append(dict(b=b,keep=k,tail=name,upper=fmt(result),inside=int(fits(result))))
 save('cancellation.tsv',out)
 folds=read('folded.tsv');grouped=read('grouped.tsv')
 for i,r,ps in rows0():
  for n in (32,64,128,243,324,364):
   for source,ds in [('magnitude',grouped),('fold',folds)]:
    v=min((q for q in ds if q['i']==str(i) and q['order']=='k' and q['K']=='0' and int(q['groups'])<=n),key=lambda q:int(q['U']))
    eff.append(dict(i=i,cap=n,method=source,scheme=v.get('scheme','ordF' if v.get('ord')=='1' else 'F'),bins=v['bins'],sectors=v.get('sectors','-'),groups=v['groups'],single=v['single'],ratio=ratio(int(v['U']),int(r['T']))))
 save('caps.tsv',eff)
 print('PASS cancellation and fixed group budgets')
if __name__=='__main__':main()
