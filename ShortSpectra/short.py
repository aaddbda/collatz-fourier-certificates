import numpy as np
from local import trans,invert,fold,rel,bands
n=729
N=n*n
M=N//9
units9=(1,4,7,2,5,8)
wrap=np.exp((-2j*np.pi/M)*np.arange(M))
def poly(x,t):
 s=units9 if t==9 else (1,2)
 a=x.reshape(-1,t).T[list(s)]
 return np.fft.ifft(a,axis=-1,norm="forward")
def energy(u):
 return np.einsum('ij,ij->j',u.real,u.real)+np.einsum('ij,ij->j',u.imag,u.imag)
def supplement(u,w=wrap):
 a,b,c,d,e,f=u
 return b*a.conj()+c*b.conj()+e*d.conj()+f*e.conj()+w*(a*c.conj()+d*f.conj())
def compute(u,extra=True):
 g=energy(u)
 mat=g.reshape(81,729)
 K=9*mat.sum(axis=0)
 Y=81*np.einsum('ij,ij->j',mat,mat)
 if not extra:return K,Y,None
 C=supplement(u).reshape(81,729)
 return K,Y,Y/3+54*energy(C)
def five(K,H):
 # 9-point DFT along each orbit, factor 1/9; s and 9-s are conjugate.
 x,y=[np.fft.rfft(z.reshape(9,81),axis=0) for z in (K,H)]
 d=(x.real*y.real+x.imag*y.imag)/9
 d[1:]*=2
 return d
def lagfive(A,B):
 # A=rho[::729], B=invert(H)
 x,y=[np.fft.ifft(z.reshape(81,9)[:,:5],axis=0,norm='forward') for z in (A,B)]
 d=(x.real*y.real+x.imag*y.imag).T*(9*729)
 d[1:]*=2
 return d
def totals(L,V):
 a=L.sum(axis=0);b=fold(V,9)
 return (a@b,fold(a,3)@fold(b,3))
def raw(K,H,V):
 a,b=fold(K*H,9),fold(V,9)
 return (a@b,fold(a,3)@fold(b,3))
def full(x,y):
 z=abs(trans(x))**2
 a=z.reshape(9,81,729).sum(axis=0)
 b=z.reshape(3,243,729).sum(axis=0)
 return a.sum(axis=0),abs(trans(y))**2,(a*a).sum(axis=0),(b*b).sum(axis=0),invert(z)
