"""Generator of flow.py against a complex-step derivative of my own right side h_t=(B-x)h_x+(aB/x)theta, theta=h-mean, a=g/G-1, g=exp(-int_x^1 theta^2/s), G=mean of g, B=xG/G(1)... (sign and normalization as in CONE_THEOREM), on smooth test functions. Difference allowed: a multiple of V_x (another label of the cones; the quotient)."""
from lib import *
for nm,N in (('3',300),('5',440)):
    b=get(nm,N)
    for tau in (-2.,-.5,.5):
        s=(b.tf+tau)/b.H%1; f=b.bg(s); x,xs,xi=f['x'],f['xs'],f['xi']; d=lambda u:(b.Dp@u+b.Dm@u)/2/xs; I=lambda u:b.C@(u*xs)
        def rhs(h,hx):
            th=xi*I(x*hx); l=I(th**2*xi); g=np.exp(l-l[-1]); G=xi*I(g); G[0]=g[0]; B=x*0+G/G[-1]; a=g/G-1; a[0]=0; return (B-x)*hx+a*B*xi*th,B
        X=x/f['rc']
        for k,p in enumerate(((1+X)**-2.,np.sin(2*np.arcsinh(X))/(1+X),x*np.exp(-3*x))):
            e=1e-20; v=I(p); r,B=rhs(f['h']+1j*e*v,f['hx']+1j*e*p); dr=np.imag(r)/e; own=d(dr)   # d_t p at fixed x
            A=b.K(f)@p+(f['B']-x)*d(p)+(2*f['a']*f['W']-1)*p; j=slice(3,-6); q=own-A; V=f['Vx']; c=(q[j]@V[j])/(V[j]@V[j]); own=own-c*V; print(nm,tau,k,'rel. max difference %.1e'%(abs(own-A)[j].max()/abs(A)[j].max()),'L2 %.1e'%(np.linalg.norm((own-A)[j])/np.linalg.norm(A[j])),flush=True)
