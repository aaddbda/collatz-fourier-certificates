from calc import *
J2=F(3,2)*(1+F(773,10**6))
bands=[52,48,45,42,40,37,35]
def old(j):return max([1]+[2**(i+1) for i,jmax in enumerate(bands) if j<=jmax])
def ncos(j):return 2*3**(j-23)
def mass(j):return A*eps*J2*ncos(j)
def base(j):return F(3,4)*(old(j)**4-1)
def extra(j):
 return 3+{53:50,54:35,55:20,56:10,57:5}.get(j,0)
def charge(j):return base(j)+F((extra(j)*2**128)//mass(j),2**128)
def floor_root(x,n):
 t=ceil(root(x,n,120)*10**10)-1
 assert F(t,10**10)**n<x<=F(t+1,10**10)**n
 return '%d.%010d'%divmod(t,10**10)
def row(j,d):
 b=charge(j)
 x=max(2*b/(d**4-1),8*a/(9*nu*d**8))
 return [j,d,floor_root(x,1),floor_root(2*x/3,2),floor_root(b/(d**4-1),2),min(3**16,ceil(J2/x)-1)]
if __name__=='__main__':
 assert sum(ncos(j) for j in range(35,97))==3**74-3**12
 cost0=sum(mass(j)*base(j) for j in range(35,97))
 cost=sum(mass(j)*charge(j) for j in range(35,97))
 assert ceil(cost0)==1624 and 305<cost-cost0<=306 and ceil(cost)==1930
 assert price==1611434 and 2**21-140798-129422-price-ceil(cost)==213568
 assert ceil(A*eps*Y)==213559
 print('base',ceil(cost0),'extra ceil',ceil(cost-cost0),'total',ceil(cost),'balance',215498-ceil(cost),'slack',215498-ceil(cost)-ceil(A*eps*Y))
 print('j old_d new_d_floor')
 for j in range(35,97):
  b=charge(j)
  assert 1+4*b/3>old(j)**4
  if j<=58:print(j,old(j),floor_root(1+4*b/3,4))
 print('j d_upper X_floor f1_floor max_product_floor cap')
 for d in (2,4,8):
  for j in range(35,59):
   if old(j)<d:print(*row(j,d))
 assert [row(j,2)[-1] for j in range(53,57)]==[36,154,764,2147]
 _,Y2,nu2,cost2=inputs(False)
 assert ceil(A*eps*Y2*F(77,100))==164441
 print('fallback',167402-ceil(cost),'slack',167402-ceil(cost)-164441)
