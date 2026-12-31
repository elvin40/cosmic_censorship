"""Leading model: wave Y_UV=(3/4)Y inside the hyperbola |UV|=Z^2/3, regular on C, zero at the core.
Modes Y=(U/|V|)^(nu/2) J_nu(sqrt(3|UV|)), J_nu(Z)=0, rate = 1+nu*log(2+sqrt3)/H.  One number Z per solution, fitted here as a diagnostic."""
import numpy as np; from scipy.special import jv; from scipy.optimize import brentq, minimize_scalar
L0=np.log(2+3**.5)
D={2:(7.69630852/2,[2.87742,1.76137,1.11295]),3:(11.3249724/2,[3.09253,2.19063,1.67934,1.12753,.71262]),4:(15.0114/2,[3.2127,2.4421,2.0138,1.5582,1.2037,.8279,.5279]),5:(18.7317/2,[3.148,2.471,2.121,1.722,1.432,1.10,.85,.55])}
def rates(Z,H,lo=-.5):
    nu=np.arange(Z+1,(lo-1)*H/L0,-.05); f=jv(nu,Z); return np.array([1+L0/H*brentq(lambda v:jv(v,Z),nu[i+1],nu[i]) for i in np.where(f[1:]*f[:-1]<0)[0]])
if __name__=='__main__':
    for n,(H,m) in D.items():
        m=np.array(m)
        def e(Z): r=rates(Z,H); return 9 if len(r)<len(m) else np.sqrt(((r[:len(m)]-m)**2).mean())
        g=np.arange(1.2*H,4*H,.05); b=g[np.argmin([e(z) for z in g])]; r=rates(b,H)
        print(n,'H %.3f best Z %.2f Z/H %.3f rms %.3f'%(H,b,b/H,e(b)),'model',np.round(r,3),'measured',m)
