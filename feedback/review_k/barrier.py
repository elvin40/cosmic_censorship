"""Referee check of FEEDBACK 3.2: identities (sympy) and orbit (own code, l=-log t)."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
w,p,K=sp.symbols('w p K',positive=True); kap=K/(1-K)
# start from the rho,H system of THEOREM A.2.1, not from FEEDBACK
rho,H,k=sp.symbols('rho H k'); kk=k**2/(1-k**2)
trho=rho-rho**2*(1+2*k*H+H**2); tH=kk*(H-1/k)+rho*H*(H**2+2*k*H-1)
wp=(-k*tH).subs({rho:-p,H:w/k}).subs(k,sp.sqrt(K)); pp=(trho).subs({rho:-p,H:w/k}).subs(k,sp.sqrt(K))
I=2*w*(1+w)*p-kap*(1-w); dI=sp.diff(I,w)*wp+sp.diff(I,p)*pp
r=sp.factor(sp.simplify(dI.subs(p,kap*(1-w)/(2*w*(1+w))))); print("I' on I=0:",r)
assert sp.simplify(r+kap*(1-2*kap)*(1-w)*(1+2*w)/(1+w)**2)==0
def orbit(K,x0=1e-3,L=None):
    q=1-K;ka=K/q;L=L or min(60/ka if ka>.5 else 40,400)
    f=lambda l,y:[ka*(1-y[0])+y[1]*y[0]*(y[0]**2/K+2*y[0]-1),-y[1]-y[1]**2*(1+2*y[0]+y[0]**2/K)]
    x=x0; w0=ka*x/2+K*(4-3*K)/(12*q*q)*x*x+K*(12*K*K-31*K+18)/(72*q**3)*x**3; p0=1/x-(2-K)/(2*q)+K*(7-3*K)/(36*q*q)*x
    s=solve_ivp(f,[-np.log(1-x),L],[w0,p0],method='LSODA',rtol=1e-12,atol=1e-300 if 0 else 1e-18)
    W,P=s.y;l=s.t;Iv=2*W*(1+W)*P-ka*(1-W)
    Cinf=(1-W)*np.exp(ka*l); # -> k c(1+kap)/lam0 
    # limit including the slope term
    s1=(1+1/K)/(1-ka); C=((1-W)-s1*P)*np.exp(ka*l)
    j=np.argmin(abs(l-min(18,L)))
    return Iv,W,C[j],l
if __name__=='__main__':
    g=np.r_[1e-4,3e-4,1e-3,3e-3,np.linspace(.005,.33,66),.331,.332,.333,.3333,.33333]
    bad=0
    for K_ in g:
        Iv,W,C,l=orbit(K_); ok=(Iv<0).all() and (W<1).all() and C>0; bad+=not ok
        if K_ in (g[0],g[1],g[2],.33,.333,.3333,.33333) or not ok or abs(K_*20-round(K_*20))<1e-9: print(f'K={K_:.5g} max I={Iv.max():.3e} max w={W.max():.6f} kc(1+kap)/lam0={C:.6g} ok={ok}')
    print('grid',len(g),'failures',bad)
    for K_ in (.3334,.34,.4): print('control K',K_,'C=',orbit(K_)[2])
