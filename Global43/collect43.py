from aggregate import *
from hashlib import sha256
def collect(n=40,step=1):
 hits={int(r['x']):r for r in read('input/hits.tsv')}
 g=defaultdict(Counter)
 focus=2356061631136595946883635427050248467696
 best=[];checksum=sha256()
 with open(f'work/k{n}_{step}/result.bin','rb') as f:
  for line in open('input/groups.tsv'):
   x,c,i=map(int,line.split());r=hits.pop(x)
   assert x==c+3**69*i and i==int(r['i'])
   head=f.read(730*16);checksum.update(head)
   a,b=struct.unpack_from('<qq',head);z=isqrt(a*a+b*b)
   l=max(z-450,int(r['f2_lo']))*int(r['f3_lo'])<<43
   u=min(z+451,int(r['f2_hi']))*int(r['f3_hi'])<<43
   w=1<<((u-1).bit_length()-3);end=(1+(u-1)//w)*w
   assert end-w<l<=u<=end and end%2**80==0
   j=int(r['j']);d=end//2**80
   t=g[j,d];t['classes']+=1
   for v,(a,b) in enumerate(struct.iter_unpack('<qq',head[16:])):
    z=isqrt(a*a+b*b);lo=max(0,z-450)**4;hi=(z+451)**4
    raw=f.read(32*(n+1));assert len(raw)==32*(n+1)
    y=[int.from_bytes(raw[k:k+32],'little') for k in range(0,len(raw),32)]
    assert max(y)==y[0] and isqrt(y[0])**2==y[0]
    if n==40 and step==1:
     checksum.update(raw[:32]);s=sum(y[3::3])
     checksum.update(s.to_bytes(32,'little'));checksum.update((sum(y[1:])-s).to_bytes(32,'little'))
    for suffix,F in (('lo',lo),('hi',hi)):
     t['Y_'+suffix]+=F
     for k,s in enumerate(y):t[f'a{k}_{suffix}']+=F*s
    if j==96 and d==40960:
     value=(y[0]*hi,x,v,z,y)
     best.append(value)
  assert not hits and not f.read(1) and len(g)==20
 if n==40 and step==1:
  assert checksum.hexdigest()=='a6a9ec8be55b6ae7597b7f5ac31583b15796e9d8991a8e7a90ceac0924ad0342'
  assert len(best)==1458
  best.sort(reverse=True)
  assert best[0][1:3]==(focus,239)
  save('special.tsv',[dict(rank=k+1,x=x,v=v,z=z,**{f'a{m}':s for m,s in enumerate(y)}) for k,(val,x,v,z,y) in enumerate(best[:2])])
 save(f'ledger{n}_{step}.tsv',[dict(j=j,right=d,**a) for (j,d),a in sorted(g.items())])
 print('PASS',n,step,len(g))
if __name__=='__main__':collect(*map(int,sys.argv[1:]))
