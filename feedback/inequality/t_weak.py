"""Weak slowly varying data w(0,xi)=eps f(eps^2 xi). Predictions: e^{-2A}=1-2int_0^tau f^2, dA=2e^{2A}int_0^tau f g, energy law E'=2a(E-1),
functional l(eta)=2int w eta_xi dxi grows like e^{2A}. Errors are divided by eps^2."""
from sim import *
from scipy.integrate import cumulative_trapezoid as ct
ts=np.linspace(0,60,240001); ka=1+.7*np.sin(4*ts); A0=ct(ka,ts,initial=0); f=np.sqrt(ka)*np.exp(-A0)
gs={'g=f':f,'g=cos(3tau)e^-tau':np.cos(3*ts)*np.exp(-ts),'g bump at tau=.5':np.exp(-((ts-.5)/.12)**2)}
if __name__=='__main__':
    print('background: a/eps^2 oscillates by factor',ka.max()/ka.min()); TT=1.5
    for e2 in (.08,.04,.02,.01):
        e=np.sqrt(e2); G=Grid(TT/e2+8/e2**.5+12/e2*.5,0.05 if e2>.015 else .08); tau=G.xi*e2; F=lambda y:np.interp(tau,ts,y)
        h=G.cum(e*F(f)); I=ct(f*f,ts,initial=0)
        for n,g in gs.items():
            J=ct(f*g,ts,initial=0); eta=G.cum(e*F(g)); L=G.run(h+1j*EPS*eta,TT/e2,store=max(1,int(.1/e2/(.6*G.d))))
            t=np.array([l[0] for l in L])*e2; A=np.array([l[1].real for l in L]); dA=np.array([l[1].imag for l in L])/EPS; P=lambda y:np.interp(t,ts,y)
            pred=1-2*P(I); dp=2*P(J)/pred; q=G.geo(L[-1][2]); w,dw=q['w'].real,q['w'].imag/EPS
            l0=2*G.cum(e*F(f)*e*F(g))[-1]; l1=2*G.cum(w*dw)[-1]
            print('eps^2=%.2f %-18s A(end)=%.3f  err e^-2A /eps^2 %.3f | err(e^-2A dA)/eps^2 %.3f (size %.3f) | l(end)/l(0)/e^{2A}-1 = %.4f, /eps^2 %.2f'%(e2,n,A[-1],abs(np.exp(-2*A)-pred).max()/e2,abs(np.exp(-2*A)*dA-2*P(J)).max()/e2,abs(2*P(J)).max(),l1/l0/np.exp(2*A[-1])-1,(l1/l0/np.exp(2*A[-1])-1)/e2),flush=True)
