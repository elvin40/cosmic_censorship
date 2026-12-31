"""Independent check: free forward ODE for the ray in the final field (field sampled off the curve)."""
import numpy as np, growth as G
for eps,nu,d in [(.2,1000,1),(.2,3000,1),(.2,3000,20),(.2,3000,60)]:
    t=np.linspace(0,1,4001); wt=np.full(4001,t[1]);wt[[0,-1]]/=2
    L=G.low(eps); z=t.copy()
    for _ in range(30): h0,k0=G.wave(*L,t,z); z=G.trap((1+h0)**-.5,t)
    x,w=G.gl(12); r=nu*(1.25+.25*x); wr=.25*nu*w; lo=1+2*h0.min()-20/nu; n=int(6*nu*(1-lo))+200; u=np.linspace(lo,1,n); wu=np.full(n,u[1]-u[0])
    for it in range(12):
        a=np.array([(np.exp(1j*ri*(np.outer(u,z)-t[None]))*(wt*(-.5)/(1+h0))[None]).sum(1)*(-1j*ri)*(1-u**2) for ri in r]).conj()
        a*=d*eps/G.norm(a,r,u,wr,wu,nu)
        h1,k1=G.wave(a,r,u,wr,wu,t,z); h0,k0=G.wave(*L,t,z)
        z2=G.trap((1+h0+h1)**-.5,t); res=abs(z2-z).max(); z=z2
    # RK2 forward integration, field evaluated at the actual position, coarse-to-fine independent of iteration
    Z=0.;W=0.;M=8000;dt=1/M
    def f(tt,zz):
        ta=np.array([tt]);za=np.array([zz]);h0,k0=G.wave(*L,ta,za);h1,k1=G.wave(a,r,u,wr,wu,ta,za);h=h0+h1;k=k0+k1
        return (1+h[0])**-.5, -.5*k[0]/(1+h[0])
    for i in range(M):
        v,_=f(i*dt,Z); v2,g=f((i+.5)*dt,Z+dt/2*v); Z+=dt*v2; W+=dt*g
    print(eps,nu,d,"max|h1| on curve %.2e"%abs(h1).max(),"res %.1e"%res,"curve shift",round(G.trap(-.5*(k0+k1)/(1+h0+h1),t)[-1],4),"forward ODE",round(W,4),"end diff*nu %.1e"%((Z-z[-1])*nu),flush=True)
