from coefficients import *
from hashlib import sha256
def main():
 src=Path('ref/conv.bin')
 assert sha256(src.read_bytes()).hexdigest()==Path('ref/streams.sha256').read_text().splitlines()[1].split()[0]
 out=[]
 with src.open('rb') as f:
  for row in read('ref/convolution.tsv'):
   i=int(row['i'])
   f.read(16)
   b=load(f);ls=[load(f) for _ in range(14)]
   s,F,G=coeff(b,ls)
   assert s==int(row['T']) and F[0][0]==int(row['F0']) and G[0][0]==int(row['H0'])
   for k in range(365):out.append(dict(i=i,k=k,x=F[0][k],y=F[1][k],u=G[0][k],v=G[1][k]))
  assert not f.read(1)
 save('coeff.tsv',out)
 print('PASS',len(out),'folded coefficients')
if __name__=='__main__':main()
