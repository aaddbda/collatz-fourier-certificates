"""Charge only the ternary remainder using pre-existing second moments."""
from base import *
from ledger import fits,allowance
def main():
 rows=read('ref/class_sums.tsv')
 out=[]
 for mode in ('normalized','shared'):
  C=Counter()
  for r in rows:
   j,d,A=[int(r[k]) for k in ('j','d','A')]
   C[j,d]=max(C[j,d],A)
  uv=defaultdict(Counter);z=q=h=exact=a=0
  for r in rows:
   j,d,A,B,BB,Z=[int(r[k]) for k in ('j','d','A','B','BB','Z')]
   c=A if mode=='normalized' else C[j,d];w=factor(j,d)
   V=N*BB-B*B
   assert 0<=V<=(N-1)*B*B
   z+=w*Z;q+=w*A*B;h+=w*c*B;a+=w*A
   # Keep the common root outside the large multipliers when rounding up.
   exact+=2*sqrtup(364*(w*c)**2*V)
   for key in [(j,d),(0,0)]:uv[key].update(dict(u=w*c*c,v=w*V))
  def value(row):return 2*sqrtup(364*row['u']*row['v'])
  charges=dict(simple=1030*h,global_CS=value(uv[0,0]),bin_CS=sum(value(v) for k,v in uv.items() if k!=(0,0)),local=exact)
  p=0
  for t in read('requests.tsv'):
   if t['mode']!=mode:continue
   assert (q,h,a)==tuple(int(t[k]) for k in ('Q','D','A'))
   b=int(t['b']);e=3**b;p=3*p+int(t['p'])
   M=q*S*e+4*p
   for variant,T in charges.items():
    err=S*T+6*1030*e*h
    assert abs(z*N*S*e-M)<=err
    def pay(ppm):
     return en(divup((M+err)*10**6+2*(e-1)*ppm*S*q,N*S*e*10**6),a,True)
    v=pay(0);upper=en(z+divup(2*err,N*S*e),a,True)
    assert v<=upper
    out.append(dict(mode=mode,b=b,method=variant,coefficient=ratio(T,h),upper=fmt(v),worst=fmt(upper),inside=int(fits(v)),ppm=allowance(pay),tail=T))
 save('energy.tsv',out)
 print('PASS',len(out),'second moment corrections')
if __name__=='__main__':main()
