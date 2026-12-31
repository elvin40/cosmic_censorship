"""psi at mu=1/2 after integration by parts: psi = F0 + a F1 + a^2 F2 (formula (F) of SQRTS.md). Checks against cone.psi; then minimizes F0, F1, F2 separately, D=1.
F0=int_0^D[P(S0+dJ^2-N)/d^2+J^4/(2d^2)]+int_D^inf P/d^2 [S0D+D^2 e_D-N_D]
F1=int_0^D 2P(S1-JB/d)/d^2+int_D^inf (P/d^2)[2S1D+2D e_D-2J B_D/d+D P]
F2=int_0^D P^2/d^2+int_D^inf (P/d^2)[E-P/2-D J^2/d^2+D P/d]"""
from cone import *;from scipy.optimize import minimize
def F(gam,e,iD):
    l=jn.diff(e);c0=lambda q:jn.r_[0.,jn.cumsum(q)];E=jn.sum(gam**2*l);J0=c0(gam*l);G0=c0(gam**2*l)
    B0=c0(J0[:-1]*l+gam*l**2/2);N0=c0(J0[:-1]**2*l+J0[:-1]*gam*l**2+gam**2*l**3/3);S0=c0(gam**2*(e[1:]**3-e[:-1]**3)/3);S1=c0(gam**2*(e[1:]**2-e[:-1]**2)/2)
    s=l[:,None]*gx[None];w=l[:,None]*gw[None];q=gam[:,None];z=lambda x:x[:-1,None];d=z(e)+s
    J=z(J0)+q*s;B=z(B0)+z(J0)*s+q*s**2/2;N=z(N0)+z(J0)**2*s+z(J0)*q*s**2+q**2*s**3/3;G=z(G0)+q**2*s;s0=z(S0)+q**2*(d**3-z(e)**3)/3;s1=z(S1)+q**2*(d**2-z(e)**2)/2
    D=e[iD];eD=E-G0[iD]
    def I(P): return P*(s0+d*J*J-N)/d**2+J**4/d**2/2, 2*P*(s1-J*B/d)/d**2, P**2/d**2
    def O(P,J,d): return P/d**2*(S0[iD]+D*D*eD-N0[iD]), P/d**2*(2*S1[iD]+2*D*eD-2*J*B0[iD]/d+D*P), P/d**2*(E-P/2-D*J*J/d**2+D*P/d)
    ins=(jn.arange(len(l))<iD)[:,None];P=G-J*J/d
    r=[jn.sum(w*jn.where(ins,x,y)) for x,y in zip(I(P),O(P,J,d))]
    R=e[-1];t=R/gx;wt=R/gx**2*gw
    return [x+jn.sum(wt*y) for x,y in zip(r,O(E-J0[-1]**2/t,J0[-1],t))],E,S1
if __name__=='__main__':
    n1=28;e=np.r_[0,np.geomspace(1e-3,1,n1),1+np.geomspace(.03,300,20)];ej=jn.array(e)
    g=jn.array(np.random.default_rng(1).normal(size=len(e)-1)/np.sqrt(e[1:]))
    f=F(g,ej,n1)[0]
    for a in (.1,1.,7.): print('check',a,float(psi(g,ej,a,n1,.5)[0]),float(f[0]+a*f[1]+a*a*f[2]))
    for i in range(3):
        def H(x):
            g=x/jn.sqrt(ej[1:]);f,E,S1=F(g,ej,n1);K=jn.sum(g**2*(ej[1:]**2-ej[:-1]**2)/2);return f[i]/(E*K,E*E,E*E/1.)[i] if i else f[0]/(E*S1[n1]+E*(E-0))
        vg=jax.jit(jax.value_and_grad(H));o=[]
        for s in range(4):
            r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],np.random.default_rng(s).normal(size=len(e)-1),jac=True,method='BFGS',options=dict(maxiter=1500));o.append(float(r.fun))
        print('F%d min'%i,o,flush=True)
