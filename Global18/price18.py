from cover import *
from budget import A,eps,nu,a,charge
from order import scores
unit=S**16
def read(path):
 return list(csv.DictReader(open(path),delimiter='\t'))
def ratio(q):return q.numerator,q.denominator
C1=ratio(S**4/(3*nu**2)); C2=ratio(a*S**10/(3*nu**2)); C3=ratio(2*nu*S**10/3)
B={j:ratio(charge(j)*S**12) for j in range(94,97)}
def mul(c,num):return c[0]*num//c[1]
def debit(w,k,kx,f,j):
 # Three integer floors. Add three units when used as an upper bound.
 return max(mul(C1,w**3),C2[0]*w*w//(C2[1]*k*k))+mul(C3,f**6)+mul(B[j],(kx*f)**2)
def bounds(w,W,f,F1,k,K,dl,du,j):
 assert 0<k<=K and 0<=w<=W and 2*w<=K**4 and k**4<=729*W
 low=(dl*f)**4*w;high=(du*F1)**4*W
 a=low-debit(W,k,K,F1,j)-3
 b=high-debit(w,K,k,f,j)
 assert a<=b
 return max(0,a),max(0,b)
def value(m):return A*eps*m/unit
def moment(fp):
 raw=fp.read(16);assert len(raw)==16
 z=isqrt(isqrt(int.from_bytes(raw,'little')))
 return max(0,z-2340)**4,(z+2341)**4
def calc(kind,data):
 reg=kind=='regular'
 path=Path('regular' if reg else '.')
 fp=open(path/'powers.bin','rb')
 if reg:
  first=open(path/'fourth_moments.bin','rb');end=open(path/'tail.bin','rb')
  oldfees=read(path/'fees.tsv')
 else:
  details=iter(open('detail.txt'))
  candidates={(int(r['row']),int(r['t'])):int(r['u']) for r in read('candidates.tsv')}
  assert len(candidates)==118
 ledger=[];logs=[];border=[];jobs=[]
 fine={}
 if reg and 'jobs' not in sys.argv:
  fine={int(u):(int(l),int(r)) for u,l,r in map(str.split,open('fine.tsv'))}
 for gi,(x,c,i) in enumerate(src[kind]):
  tag=by_panel[c];j=active[tag];e=data[x]
  assert e['panel']==tag and int(e['i'])==i and int(e['j'])==j
  l,r=norm(*struct.unpack('<qq',fp.read(16)),450)
  l=max(l,int(e['f2_lo']));r=min(r,int(e['f2_hi']));assert l<=r
  dl=l*int(e['f3_lo'])*2**43;du=r*int(e['f3_hi'])*2**43
  assert panels[tag][1]*S**2<dl<=du
  L0=U0=zero=paid=amb=energy=0
  vals=list(scores(fp.read(729*32)))
  if reg:vals.sort(reverse=True)
  for z,(b,t,f,F1,k,K) in enumerate(vals):
   u=x+t*L
   if reg:
    w,W=moment(first if z<243 else end)
   else:
    gate=(64*du*b)**4
    if (gi,t) not in candidates:
     assert gate<=1458*unit
     paid+=1;continue
    assert candidates.pop((gi,t))==u
    v=[norm(*map(int,next(details).split()),450) for _ in range(729)]
    w=sum(a**4 for a,_ in v);W=sum(a**4 for _,a in v)
    assert sum(x1*x1 for x1,_ in v)<=K*K and sum(y1*y1 for _,y1 in v)>=k*k
    eta=(64*f*dl)**4*w;ETA=(64*F1*du)**4*W
    energy+=int(gate>1458*unit)
    if ETA<=729*unit:
     paid+=1;continue
    assert eta>729*unit and gate>1458*unit
   m,M=bounds(w,W,f,F1,k,K,dl,du,j)
   if not m and M:
    assert reg
    jobs.append((u,j,int(e['f3_lo']),int(e['f3_hi'])))
    if 'jobs' not in sys.argv:
     a1,b1=fine.pop(u)
     m=max(m,a1);M=min(M,b1);assert 0<=m<=M
     border.append((tag,i,t,u,m,M))
   if M==0:zero+=1
   elif m==0:amb+=1
   if not reg or not m:logs.append(dict(panel=tag,i=i,t=t,u=u,lo=m,hi=M))
   L0+=m;U0+=M
  if reg:
   oldfee=oldfees[gi]
   assert int(oldfee['row'])==gi and int(oldfee['j'])==j
   assert int(oldfee['lo243'])<=2*U0 and int(oldfee['hi243'])>=2*L0
  ledger.append(dict(panel=tag,j=j,row=gi,x=x,i=i,energy=energy,paid=paid,zero=zero,ambiguous=amb,positive=729-paid-zero-amb,lo=L0,hi=U0))
 assert not fp.read()
 if reg:assert not first.read() and not end.read()
 else:assert not candidates and next(details,None) is None
 if reg and 'jobs' in sys.argv:
  from fine18 import refine_job
  import multiprocessing as mp
  print('refine',len(jobs),flush=True)
  with mp.get_context('fork').Pool(5) as pool, open('fine.tsv','w') as out:
   for row in pool.imap(refine_job,jobs):print(*row,sep='\t',file=out,flush=True)
  return
 assert not fine
 l=sum(e['lo'] for e in ledger);h=sum(e['hi'] for e in ledger)
 print(kind,'x',len(ledger),'base',len(ledger)*729,'energy paid zero ambiguous positive',*(sum(e[k] for e in ledger) for k in ['energy','paid','zero','ambiguous','positive']),'refined',len(border),'cost',float(value(l)),float(value(h)))
 save(kind+'_ledger.tsv',ledger);save(kind+'_signs.tsv',logs)
 return ledger
if __name__=='__main__':
 if 'regular' in sys.argv or 'jobs' in sys.argv:
  data={e['x']:e for tag in panels if '_' in tag for e in verify(tag)[1]}
  calc('regular',data)
 else:
  data={int(e['x']):e for e in read('hits18.tsv')}
  assert len(data)==2313
  calc('regular',data);calc('directed',data)
