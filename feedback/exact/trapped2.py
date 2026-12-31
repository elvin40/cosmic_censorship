"""Improved search for trapped spheres in the slice w=1, c != 0: extra shift sigma += f(rho,psi) and angular modulation; Nelder-Mead on the worst point."""
import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from trapped import gf,dgf
from scipy.optimize import minimize
def emb(a,b,ep,cc,q,sg):
    rho1,beta=1+np.exp(q[0]),np.exp(q[1]); 
    if a<0: rh=rho1*(1+a); z=0.
    else:
        rh=rho1*np.exp(beta*np.sin(a)); t=np.linspace(0,a,9); R=rho1*np.exp(beta*np.sin(t)); A=ep*R**2*(R**2-1)/(1+ep**2*R**2); G=1+ep**2*R**4; H=1+ep**2*R**2
        gzz=H/G; gpp=gzz*A**2+R**2*G/H; ze=gzz-(gzz*A)**2/gpp; v=np.sin(t)*beta*R*np.sqrt(G/ze)*np.exp(q[2]); z=(a/24)*(v[0]+4*v[1::2].sum()+2*v[2:-1:2].sum()+v[-1])
    c2,s2=np.cos(2*b),np.sin(2*b); rh=rh*(1+(rh/rho1)**2/(1+(rh/rho1)**2)*(q[3]*c2+q[4]*s2))
    f=rh**2*(q[5]*c2+q[6]*s2)+rh**4*(q[7]*c2+q[8]*s2)
    return np.array([1-cc*rh**2*s2,rh*np.cos(b),rh*np.sin(b),sg*-z+f])
def H(a,b,ep,cc,q,sg,d=2e-3):
    E=lambda i,j:emb(a+i*d,b+j*d,ep,cc,q,sg); P=E(0,0)
    Pa=(E(1,0)-E(-1,0))/2/d; Pb=(E(0,1)-E(0,-1))/2/d; Paa=(E(1,0)+E(-1,0)-2*P)/d**2; Pbb=(E(0,1)+E(0,-1)-2*P)/d**2; Pab=(E(1,1)-E(1,-1)-E(-1,1)+E(-1,-1))/4/d**2
    G=np.array(gf(*P[:3],ep,cc),float); D=np.array(dgf(*P[:3],ep,cc),float); Gi=np.linalg.inv(G)
    Gu=np.einsum('am,mbc->abc',Gi,.5*(D+D.transpose(0,2,1)-np.einsum('bca->abc',D))); e=np.array([Pa,Pb]); h=e@G@e.T; hi=np.linalg.inv(h)
    V=hi[0,0]*Paa+2*hi[0,1]*Pab+hi[1,1]*Pbb+np.einsum('abc,ij,ib,jc->a',Gu,hi,e,e); V=V-(hi@(e@G@V))@e
    # unit normal of slice w=1: n_a ~ -dw ; past = increasing w
    dw=np.array([1,2*cc*P[2],2*cc*P[1],0]); up=Gi@dw; N2=dw@up
    if N2>=0 or np.linalg.eigvalsh(h)[0]<=0: return 10.+max(N2,0)
    T=V@dw/np.sqrt(-N2) ; S=np.sqrt(max(V@G@V+T*T,0)) # V = -(..)n + spatial; past component T>0
    return (S-T)/(abs(T)+S+1e-12)      # <0 iff trapped
def worst(q,ep,cc,A,B):
    w=-9.
    for a in A:
        for b in B:
            for sg in (1,-1): w=max(w,H(a,b,ep,cc,q,sg))
    return w
if __name__=='__main__':
    A=np.r_[-.95,-.6,-.35,-.15,-.03,np.linspace(.03,np.pi/2-.01,8)]; B=np.arange(14)*np.pi/14+.05
    A2=np.r_[np.linspace(-.97,-.01,16),np.linspace(.01,np.pi/2-.01,24)]; B2=np.arange(16)*np.pi/16
    for ep in [float(v) for v in sys.argv[1:]]:
        cm=1/np.sqrt(1+ep**2)   # slice w=1 is spacelike for rho^2 < cm/c
        q=np.array([-1.,-.3,0,0,0,0,0,0,0.])
        for rr in ((80,40,28,20,14,10,7,5,3.5) ):
            cc=cm/rr; best=None
            for q0 in (q,np.array([-1.5,-.7,0,0,0,0,0,0,0.]),np.array([-1.,-.3,.7,0,0,0,0,0,0.]),np.array([-1.,-1.,.7,0,0,0,0,0,0.])):
                r=minimize(worst,q0,args=(ep,cc,A,B),method='Nelder-Mead',options=dict(maxfev=700,initial_simplex=np.vstack([q0]+[q0+.2*np.eye(9)[i]*(1 if i<3 else .3) for i in range(9)])))
                if best is None or r.fun<best.fun: best=r
                if best.fun<-.02: break
            q=best.x; print(ep,'cm/c',rr,'c',round(cc,4),'worst coarse',round(best.fun,4),'fine',round(worst(q,ep,cc,A2,B2),4),'q',np.round(q,2),flush=True)
            if best.fun>.2: break
