from local import files,savep,S
from short import *
from references import read
def corr(u):
 g=energy(u);c=supplement(u)
 out=np.empty(3*M,complex)
 out[::3]=invert(g)
 out[1::3]=invert(c)
 out[2::3]=out[1::3][::-1].conj()
 return out
def explicit(x,step):
 z=energy(poly(x,step))
 return invert(z)
def verify():
 out=[]
 for j,(t,x,y) in enumerate(files()):
  assert not np.any(x[::3])
  K,H,Y,T,rho=full(x,y)
  u=poly(x,9);g=energy(u);C=supplement(u)
  R=corr(u)
  S3=explicit(x,3)
  s=energy(poly(x,3)).reshape(3,M)
  cf=np.exp(2j*np.pi*np.arange(M)/(3*M))
  model=g[None,:]+2*(C[None,:]*cf[None,:]*np.exp(2j*np.pi*np.arange(3)/3)[:,None]).real
  k,q,z=compute(u)
  L=lagfive(R[::243],invert(H))
  A=bands(R[::243],9);B=bands(invert(H),9)
  # Explicit convolution carry, without using the Hermitian reduction
  shift=np.exp(2j*np.pi*np.arange(81)/81)[:,None]
  P=A*B[:,(-np.arange(9))%9]*6561
  wrong=P.sum(axis=1).real
  P[:,1:]*=shift
  D=P[:,:5].real.copy().T;D[1:]*=2
  errGamma=max(rel(model,s),rel(invert(C),rho[3::9]),rel(R,rho[::3]),rel(S3,rho[::3]))
  err9=max(rel(R[::3],rho[::9]),rel(9*g,abs(trans(x)).reshape(9,-1).__pow__(2).sum(axis=0)))
  errK=max(rel(k,K),rel(q,Y),rel(z,T))
  errL=max(rel(D,L),rel(P.sum(axis=1),fold(K*H,9)),rel(L,five(K,H)))
  e27=max(rel(fold(L.sum(axis=0),3),fold(K*H,27)),rel(729*27*(bands(R[::243],27)*bands(invert(H),27).conj()).sum(axis=1),fold(K*H,27)))
  errR=max(rel(invert(g)[::81]*729,invert(K)),rel(729*trans(R[::243]),K))
  errs=[err9,errGamma,errK,errL,e27,errR]
  assert max(errs)<1e-9,(t,errs)
  r=fold(K*H,9)
  bad=[rel(wrong,r),rel(L[0],r),rel(abs(L).sum(axis=0),r),rel(invert(supplement(u,1.)),rho[3::9]),rel(invert(g).real,rho[::9])]
  assert min(bad)>1e-7,(t,bad)
  p0,f=read(t)
  ce=max(abs(q**.25*S-p0[3]).max(),abs(z**.25*S-p0[4]).max(),abs(k**.5*S-p0[0]).max(),abs(H**.5*S-f).max());assert ce<32
  out.append(dict(case=t['case'],mode=t['mode'],i=t['i'],rho9=err9,extra3=errGamma,norms=errK,left=errL,mod27=e27,recover=errR,center=ce,
     **dict(zip(['noCarry','zeroOnly','absLeft','noWrap','dropIm'],bad))))
 savep('probe',out)
 print('PASS full/short comparisons',len(out),'max errors',max(max(t[k] for k in list(t)[3:9]) for t in out),'min negative control',min(min(list(t.values())[-5:]) for t in out))
if __name__=='__main__':verify()
