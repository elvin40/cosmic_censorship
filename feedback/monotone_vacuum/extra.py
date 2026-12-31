"""(a) small-cone law W' -> (8 pi/45) s^4 (|E|^2+|B|^2); (b) W/(8 pi lam) for long Kasner cones; (c) Kasner cone N near its special generators: exponent (1-p_i)/(1-p_j)."""
import numpy as np
from torsion import cone
R=cone(64,[.005,.01,.02],200); E2=24/81
for r in R: print("s=%.3f W'/(8pi/45 s^4 |E|^2)=%.5f"%(r[0],r[2]/(8*np.pi/45*r[0]**4*E2)))
ls=np.geomspace(1,3e4,16); R=cone(256,ls,600)
for r in R[::3]: print("lam=%9.2f W/(8pi lam)=%.5f W'/(8pi)=%.5f <th^2 dA>/16pi=%.4f"%(r[0],r[1]/8/np.pi/r[0],r[2]/8/np.pi,r[3]))
g,w=np.polynomial.legendre.leggauss(4000)
def N(p,i,j,eps): # ray in the (i,j) plane with momenta (1,eps); s in log variable from 0 to 1
    u=(g-1)/2*400; s=np.exp(u); W=w*200*s; D=np.sqrt(s**(-2*p[i])+eps**2*s**(-2*p[j]))
    # deficit of x_i relative to the axis, written without cancellation
    a=s**(-p[i]); return (W*a*(1-a/D)).sum(),(W*eps*s**(-2*p[j])/D).sum()
for nm,p in(("(-1,2,2)/3",(-1/3,2/3,2/3)),("golden",((1-5**.5)/4,.5,(1+5**.5)/4))):
    for i,j in((0,1),(0,2),(1,2)):
        if p[i]==p[j]: continue
        a=N(p,i,j,1e-7);b=N(p,i,j,1e-9); print(nm,"axis",i+1,"toward",j+1,"exponent %.4f  (1-p_i)/(1-p_j)=%.4f"%(np.log(a[0]/b[0])/np.log(a[1]/b[1]),(1-p[i])/(1-p[j])))
