from math import prod,gcd
M=3**12
def factors(k):
 f=set();i=2
 while i*i<=k:
  while k%i==0:f.add(i);k//=i
  i+=1
 if k>1:f.add(k)
 return f
def primes(M=M):
 pairs=[]
 for i in range((2**61-2)//(M<<25),0,-1):
  p=(M<<25)*i+1
  if pow(2,p-1,p)!=1:continue
  F={2,3}|factors(i)
  for g in range(2,100):
   if pow(g,p-1,p)==1 and all(gcd(p,pow(g,(p-1)//f,p)-1)==1 for f in F):
    pairs.append((p,g));break
  if len(pairs)==5:break
 assert len(pairs)==5 and prod(p for p,g in pairs)>2**275
 return pairs
if __name__=='__main__':
 for p,g in primes():print(p,g)
