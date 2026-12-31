"""k-self-similar Einstein-scalar solutions (Christodoulou 1994, eqs (0.26),(0.27)): continuations across the past cone N and,
by time reflection, across the future cone H. th = r phi_r along the family of cones transversal to the cone in question.
Near the cone: th = 1/k + b|beta|^kap + O(beta), kap = k^2/(1-k^2). beta<0: center side, beta>0: exterior side.
Prints: b_reg (regular center), the open interval (b-,b+) of exteriors with a regular second cone, the reflection check, mass table."""
import numpy as np
from scipy.integrate import solve_ivp
def rhs(k):
    q=1-k*k
    def f(s,y):                                   # y=(alpha=1/beta, th)
        a,t=y; return [-q*a*a+((t+k)**2+q)*a, k*a*(k*t-1)+((t+k)**2-1-k*k)*t]
    return f
def e2l(k,a,t): return 1+k*k+(t+k)**2/(a-1)       # e^{2 lambda}=1/(1-2m/r)
def desing(k,b,sg,dense=False):                    # integrate in L=log|beta|, th=1/k+b|beta|^kap+beta G; stop at |beta| P = q/2 or L=-1
    q=1-k*k; kap=k*k/q; L0=-30.-max(0,np.log(abs(b*k)+1e-300)/kap)
    def g(L,y):
        G=y[0]; be=sg*np.exp(L); u=b*np.exp(kap*L)+be*G; t=1/k+u; N=((t+k)**2-1-k*k)*t; P=(t+k)**2+q
        return [(N+kap*u*P)/(q-P*be)-(1-kap)*G]
    def ev(L,y): t=1/k+b*np.exp(kap*L)+sg*np.exp(L)*y[0]; return np.exp(L)*((t+k)**2+q)/q-.5
    ev.terminal=True
    u=b*np.exp(kap*L0); t=1/k+u; G0=(((t+k)**2-1-k*k)*t+kap*u*((t+k)**2+q))/q/(1-kap)
    r=solve_ivp(g,[L0,-1.],[G0],method='LSODA',rtol=1e-11,atol=1e-11,events=[ev]); L=r.t[-1]; be=sg*np.exp(L); return [1/be,1/k+b*np.exp(kap*L)+be*r.y[0,-1]]
def orbit(k,b,sg,S=60,dense=False):
    ev=lambda s,y:abs(y[1])-1e3; ev.terminal=True; d=-1 if sg<0 else 1     # center side: decreasing r
    return solve_ivp(rhs(k),[0,d*S],desing(k,b,sg),method='LSODA',rtol=1e-11,atol=1e-12,events=[ev],dense_output=dense)
def side_center(k,b):
    r=orbit(k,b,-1); return np.sign(r.y[1,-1]) if abs(r.y[1,-1])>.3 else 0
def bis(f,a,b,n=60):
    fa=f(a)
    for _ in range(n):
        c=(a+b)/2
        if f(c)==fa: a=c
        else: b=c
    return (a+b)/2
def ext(k,b):                                      # +1: trapped, th->+inf; -1: trapped, th->-inf; 0: regular second cone (P0)
    r=orbit(k,b,1); a,t=r.y[:,-1]; return 0 if abs(a-1)+abs(t+k)<.05 else 1 if t>0 else -1
def reflect(k,b):
    """b- at the second cone of the exterior with coefficient b at the first; returns coefficient and max ODE defect of the reflected orbit"""
    r=orbit(k,b,1,S=45,dense=True); kap=k*k/(1-k*k); s=np.linspace(r.t[0],r.t[-1],400001); a,t=r.sol(s)
    z=-(t+k*a)/(a-1); A=(t-z)/(t+k)                # zeta and reflected alpha
    # orbit equation dz/dA from the reflected system
    i=np.where((A>5)&(A<1e4))[0]; f=rhs(k)(0,[A[i],z[i]]); d=np.gradient(z,s)[i]/np.gradient(A,s)[i]; de=np.max(abs(d-f[1]/f[0])/abs(d))
    j=np.where((A>3e2)&(A<3e5))[0]; j=j[::max(1,len(j)//200)]; u=z[j]-1/k; be=1/A[j]
    M=np.array([be**kap,be,be**(1+kap),be**(1+2*kap),be**2,be**(1+3*kap)]).T; w=1/np.sqrt(be); c=np.linalg.lstsq(M*w[:,None],u*w,rcond=None)[0]; return c[0],de
if __name__=='__main__':
    print('  k^2     kappa    b_reg(center)     b-            b+          reflected coefficient at 3 interior points (b -> F(b), F(F(b)), defect)')
    for K in (.05,.1,.15,.2,.25,.3,.32):
        k=np.sqrt(K); B=60./k**2
        br=bis(lambda b:side_center(k,b)>0,-B,B,55)
        bp=bis(lambda b:ext(k,b)==1,-B,0.,50); 
        bm=bis(lambda b:ext(k,b)==-1,-B*5,bp-1e-9*abs(bp),55)
        out=[]
        for f in (.25,.5,.75):
            b=bm+f*(bp-bm); F,d=reflect(k,b); FF=reflect(k,F)[0] if bm<F<bp else np.nan; out.append('%.4f->%.4f->%.4f (%.0e)'%(b,F,FF,d))
        print('%.3f %9.5f %13.7f %13.7f %13.7f  '%(K,K/(1-K),br,bm,bp),' '.join(out),flush=True)
    K=.2; k=np.sqrt(K); B=60./K; br=bis(lambda b:side_center(k,b)>0,-B,B,55)
    print('\ncenter side, k^2=%.2f, b_reg=%.6f. Columns: end value th, predicted -k+-sqrt(1+k^2), min over r of e^{-2lam}... 2m/r at r/r_H = .9 .7 .5 .3 .1 .03'%(K,br))
    for db in (-20,-5,-1,-.1,-.01,0,.01,.1,1,5,20):
        r=orbit(k,br+db,-1,S=40 if db else 12,dense=True); rr=np.array([.9,.7,.5,.3,.1,.03]); s=np.log(rr)  # s=0 is |beta|=e^{L1}, r=r_H(1+O(beta))
        a,t=r.sol(s); print('%7.2f  th_end %9.6f  '%(db,r.y[1,-1]),' '.join('%11.4g'%(1-1/x) for x in e2l(k,a,t)))
    print('predicted',-k+np.sqrt(1+K),-k-np.sqrt(1+K))
