from shared import *
from hashlib import sha256
def validate():
 # Directed error arithmetic for the new first-block map.
 r=Q(1,S)
 assert (1+32*r)**6<=1+193*r
 assert 3*(S+193)*H+1458 < 2**55
 err=3*193+Q(1458,H)
 err=(3*S+err)*(1+3*r)**6-3*S+Q(1456,H)*(1+3*r)**6
 err=(3*S+err)*(1+30*r)-3*S+Q(2,H)+2
 assert err<750 and 486*err**2 < (54*320)**2
 assert 486*(3*193+1)**2 < (54*240)**2
 assert Q(486*(3*193+2),1458)<210
 assert sum(weights)==196 and 14**2==196 and pow(2,344,729)==pow(2,532,729)*pow(2,-188,729)%729
 # Check all fee totals again from integer class statistics.
 bins=defaultdict(Counter);V=read('class_sums.tsv')
 assert len(V)==670
 for (i,x,r),z in zip(coords(),V,strict=True):
  a={k:int(v) for k,v in z.items()};n=a['n']
  assert i==a['i'] and x==a['x'] and int(r['j'])==a['j'] and n==729
  assert a['sorted']>=a['Z']>=a['L'] and a['sorted']>=a['mean']
  assert 14*a['zero']<=a['Z']<=196*a['zero']
  assert 0<=n*a['cauchy']-a['A']*a['B'] and (n*a['cauchy']-a['A']*a['B'])**2 >= (n*a['AA']-a['A']**2)*(n*a['BB']-a['B']**2)
  bins[a['j'],a['d']].update(a)
 ref={(int(r['j']),int(r['right'])):r for r in read('ref/ledger13_1.tsv')}
 assert set(ref)==set(bins) and len(bins)==20
 out=[];tot=Counter()
 for (j,d),z in sorted(bins.items()):
  w=factor(j,d);r=ref[j,d]
  assert int(r['Y_lo'])==z['Ylo'] and int(r['Y_hi'])==z['A']
  ll,uu=[en(sum(weights[k]*int(r[f'a{k}_{s}']) for k in range(14)),int(r['Y_'+s]),up,600) for up,s in enumerate(['lo','hi'])]
  L=en(z['L'],z['Ylo'],False);U=en(z['Z'],z['A'],True)
  assert max(ll,L)<=min(uu,U)
  # Diagnostic on the same continuous Fejer expression (not the original residual).
  a=dict(old_lo=ll,old_hi=uu,new_lo=L,new_hi=U,sorted=en(z['sorted'],z['A'],True),cov=en(z['cauchy'],z['A'],True))
  tot.update({k:w*v for k,v in a.items()})
  out.append(dict(j=j,right=d,**{k:fmt(v*w,not k.endswith('_lo')) for k,v in a.items()}))
 out.append(dict(j='all',right='',**{k:fmt(v,not k.endswith('_lo')) for k,v in tot.items()}))
 assert out[-1]['old_hi']=='185859.960438' and out[-1]['new_hi']=='185857.410051'
 save('reconcile.tsv',out)
 for n in (64,256):
  c=defaultdict(Counter)
  for v in read(f'cells{n}.tsv'):
   j,d,b,y,h,m,num=(int(v[k]) for k in ('j','d','cell','A','B','M','n'))
   # Upper cut from binary search, independent of recursive root.
   l=0;u=1<<(b//n+1)
   while u-l>1:
    t=(l+u)//2
    if (t**n).bit_length()<=b+1:l=t
    else:u=t
   assert root(m)**4==m and (root(m)**n).bit_length()-1==b and m<=l**4
   c[j,d].update(dict(Y=y,max=m*h,fixed=l**4*h,n=num))
  assert set(c)==set(bins)
  for g,t in c.items():assert t['Y']==bins[g]['A'] and t['n']==bins[g]['n']
  q=next(r for r in read('conditioning.tsv') if int(r['subdivisions'])==n)
  for k in ['max','fixed']:
   assert fmt(sum(factor(*g)*en(t[k],t['Y'],True) for g,t in c.items()))==q['maximum' if k=='max' else 'fixed']
 print('PASS 670 classes, 20 bins, fixed endpoints, error bounds',out[-1])
def old_stream(path):
 p=Path(path)
 assert sha256(p.read_bytes()).hexdigest()=='c0f79e44e947ff37252386897024210a65280b82d48af048f477f0d878df2fbe'
 top=0
 with open('work/class.bin','rb') as f,open(p,'rb') as earlier:
  for _ in range(670):
   assert f.read(730*16)==earlier.read(730*16)
   for i in range(729):
    v=earlier.read(448);u=f.read(448)
    E=isqrt(int.from_bytes(v[:32],'little'))
    delta=920*(2*(isqrt(E//2916)+1)+920)*2916
    for a in range(0,448,32):
     r=int.from_bytes(u[a:a+16],'little',signed=True);s=int.from_bytes(u[a+16:a+32],'little',signed=True)
     e=abs(isqrt(r*r+s*s)-isqrt(int.from_bytes(v[a:a+32],'little')))
     assert e<=delta+1;top=max(top,e*1000000//(delta+1))
  assert not f.read(1) and not earlier.read(1)
 print('PASS 488430*14 magnitudes vs archived Global43, max bound fraction ppm floor',top)
if __name__=='__main__':
 import sys
 validate()
 if len(sys.argv)>1:old_stream(sys.argv[1])
