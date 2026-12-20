"""Find peak candidates by the zero lag alone, independently of the other lags."""
from core import *
import struct
from pathlib import Path
def main():
 hits={int(r['x']):r for r in read('input/hits.tsv')}
 focus=(2356061631136595946883635427050248467696,239)
 top=defaultdict(list)
 with open('work/k13_1/result.bin','rb') as fp:
  for line in open('input/groups.tsv'):
   x=int(line.split()[0]);r=hits.pop(x)
   a,b=struct.unpack('<qq',fp.read(16));d=min(isqrt(a*a+b*b)+451,int(r['f2_hi']))*int(r['f3_hi'])<<43
   w=1<<((d-1).bit_length()-3);edge=(d+w-1)//w*w>>80
   g=int(r['j']),edge
   v=fp.read(729*16)
   for i,(re,im) in enumerate(struct.iter_unpack('<qq',v)):
    z=isqrt(re*re+im*im)
    e=int.from_bytes(fp.read(32),'little');fp.seek(32*13,1)
    assert isqrt(e)**2==e
    k=isqrt(isqrt(e)//2916)
    low=(max(0,z-450)*max(0,k-600))**4;high=((z+451)*(k+601))**4
    top[g].append((factor(*g)*high,factor(*g)*low,x,i,r['panel']))
  assert not hits and not fp.read()
 a=sorted(top[G],reverse=True)
 assert a[0][2:4]==focus and a[0][1]>a[1][0]
 peak=a[0]
 rows=[]
 for label,it in [('all',sum(top.values(),[])),('96',[r for g in top if g[0]==96 for r in top[g]]),('96_40960',a)]:
  low=1+sum(t[1]>peak[0] for t in it)
  high=1+sum(t[0]>=peak[1] and t!=peak for t in it)
  best=max(t[0] for t in it if t!=peak)
  rows.append(dict(scope=label,n=len(it),rank_lo=low,rank_hi=high,peak_lo=fmt(peak[1]//81,False),peak_hi=fmt((peak[0]+80)//81),max_other_hi=fmt((best+80)//81)))
 save('rank.tsv',rows)
 print(rows)
if __name__=='__main__':main()
