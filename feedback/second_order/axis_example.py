"""Ray on the axis, polarized axisymmetric waves: low wave (p+,D in [.5,1.5]) x high wave (p+ in nu*[.5,1.5], D in [.5,1.5]),
critical sizes normalized to 1. Second-order change of log(-p_t) over 0<t<T, optimal relative phase. vacuum vs metric eta+h1 only."""
import numpy as np
from kernel import *
from resonant import avg
def nodes(n): x,w=np.polynomial.legendre.leggauss(n); return 1+x/2,w/2
def run(nu,T,n,naz):
    x,w=nodes(n); az=2*np.pi*(np.arange(naz)+.5)/naz
    def nrm(P): return np.sqrt(sum(w[i]*w[j]*P*((P*x[i]+x[j])/2)**4 for i in range(n) for j in range(n)))
    out=np.zeros((2,2),complex)
    for i in range(n):
      for j in range(n):
        for k in range(n):
          for l in range(n):
            r1,r2=(x[i]+x[j])/2,(nu*x[k]+x[l])/2; W=w[i]*w[j]*w[k]*w[l]*nu*r1*r2
            for si,sg in enumerate((1,-1)):
                r=np.mean([parts(*wave(x[i],x[j],0),*wave(nu*x[k],x[l],f,sg)) for f in az],axis=0)
                d=-(x[j]+sg*x[l]); ph=(np.expm1(1j*d*T)/(1j*d) if abs(d)>1e-12 else T)
                out[si]+=W*ph*np.array([r.sum(),r[1:].sum()])
    return np.abs(out).sum(0)/(nrm(1.)*nrm(nu))
for T in (1.,8.):
    for nu in (4,16,64,256,1024,4096):
        a=run(nu,T,3,24);b=run(nu,T,5,36); print("T",T,"nu",nu,"vacuum",a[0],b[0],"model",a[1],b[1],"model/nu^.5",b[1]/nu**.5,flush=True)
