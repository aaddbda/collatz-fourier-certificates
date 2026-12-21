def conv(a,b):
 # Signed circular convolution by one product modulo 2^(8*d*n)-1.
 n=len(a);assert len(b)==n
 dx=max(abs(x).bit_length() for x in a)
 dy=max(abs(y).bit_length() for y in b)
 d=(dx+dy+n.bit_length()+10)//8
 one=1<<(8*d);off=one//2
 mod=(1<<(8*n*d))-1
 def pack(a,h):
  M=1<<h
  return int.from_bytes(b''.join((v+M).to_bytes(d,'little') for v in a),'little')
 # Remove the two added offsets and add a half-digit wrap bias.
 bias=off-((sum(a)<<dy)+(sum(b)<<dx)+(n<<(dx+dy)))
 zz=pack(a,dx)*pack(b,dy)+int.from_bytes(bias.to_bytes(d,'little')*n,'little')
 z=((zz&mod)+(zz>>(8*n*d)))%mod
 data=z.to_bytes(n*d,'little')
 out=[int.from_bytes(data[k:k+d],'little')-off for k in range(0,len(data),d)]
 assert sum(out)==sum(a)*sum(b)
 return out
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def square(a,b):
 return conv(add(a,b),sub(a,b)),[2*x for x in conv(a,b)]
def reflect(a):return a[:1]+a[:0:-1]
def autocorr(a,b):
 x,y=reflect(a),reflect(b)
 return add(conv(a,x),conv(b,y)),sub(conv(b,x),conv(a,y))
