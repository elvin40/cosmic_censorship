"""is inner integral + my lower bound of the outer integral >=0 ? D=1, gam on [0,1]."""
from cone import *;from scipy.optimize import minimize
def I(gam,e):
    l=jn.diff(e);c0=lambda q:jn.r_[0.,jn.cumsum(q)];J0=c0(gam*l);G0=c0(gam**2*l)
    B0=c0(J0[:-1]*l+gam*l**2/2);N0=c0(J0[:-1]**2*l+J0[:-1]*gam*l**2+gam**2*l**3/3);S0=c0(gam**2*(e[1:]**3-e[:-1]**3)/3);S1=c0(gam**2*(e[1:]**2-e[:-1]**2)/2)
    s=l[:,None]*gx[None];w=l[:,None]*gw[None];q=gam[:,None];z=lambda x:x[:-1,None];d=z(e)+s
    J=z(J0)+q*s;B=z(B0)+z(J0)*s+q*s**2/2;N=z(N0)+z(J0)**2*s+z(J0)*q*s**2+q**2*s**3/3;G=z(G0)+q**2*s;s0=z(S0)+q**2*(d**3-z(e)**3)/3;s1=z(S1)+q**2*(d**2-z(e)**2)/2;P=G-J*J/d
    a=jn.sum(w*(P*(s0+d*J*J-N)/d**2+J**4/d**2/2));b=jn.sum(w*2*P*(s1-J*B/d)/d**2)
    return a,b,(J0[-1],B0[-1],G0[-1]-J0[-1]**2,N0[-1],S0[-1],S1[-1])
def H0(g,e):
    a,_,(U,b,p,m,s0,s1)=I(g,e);D=s0-m;return (a+jn.where(D>0,D*p,D*(p+U*U)))/((p+U*U)*s0)
def H1(g,e):
    _,a,(U,b,p,m,s0,s1)=I(g,e);return (a+p*(p+2*s1-b*b/8-U*b))/((p+U*U)*s1)
def I0only(g,e):
    a,_,(U,b,p,m,s0,s1)=I(g,e);return a/((p+U*U)*s0)
def I1only(g,e):
    _,a,(U,b,p,m,s0,s1)=I(g,e);return a/((p+U*U)*s1)
if __name__=='__main__':
    e=np.r_[0,np.geomspace(1e-4,1,45)];ej=jn.array(e)
    for H in (H0,H1,I0only,I1only):
        vg=jax.jit(jax.value_and_grad(lambda x:H(x/jn.sqrt(ej[1:]),ej)));o=[]
        for s in range(5):
            r=minimize(lambda x:[np.asarray(t,float) for t in vg(x)],np.random.default_rng(s).normal(size=len(e)-1),jac=True,method='BFGS',options=dict(maxiter=1500));o.append(float(r.fun))
        print(H.__name__,o,flush=True)
