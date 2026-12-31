# Linearized cone flow at the smooth self-similar states; also checks the transport law for w=r h_r.
# H_T = -(x-gb/2)H' + (g-gb)(H-Hb)/(2x),  g=exp(int_0^x (H-Hb)^2/x), bars = averages over [0,x].
import numpy as np
from numpy.polynomial import chebyshev as C
from scipy.integrate import solve_ivp
def ops(N,xb):
    s=np.cos(np.pi*np.arange(N,-1,-1)/N); x=xb*(s+1)/2; x[0]=0
    V=C.chebvander(s,N); Vi=np.linalg.inv(V)
    D=np.zeros((N+1,N+1)); I=np.zeros((N+1,N+1))
    for j in range(N+1):
        e=np.zeros(N+1); e[j]=1
        D[:,j]=C.chebval(s,C.chebder(e))*2/xb
        I[:,j]=C.chebval(s,C.chebint(e,lbnd=-1))*xb/2
    D=D@Vi; I=I@Vi
    A=I.copy(); A[1:]/=x[1:,None]; A[0]=0; A[0,0]=1
    return x,D,I,A
def fields(H,o):
    x,D,I,A=o; th=H-A@H; q=np.empty_like(th); q[1:]=th[1:]/x[1:]; q[0]=(D[0]@H)/2
    g=np.exp(I@(th*q)); gb=A@g
    return th,q,g,gb
def F(H,o):
    x,D,I,A=o; th,q,g,gb=fields(H,o)
    return -(x-gb/2)*(D@H)+(g-gb)*q/2
def jac(H,o):
    n=len(H); J=np.zeros((n,n))
    for j in range(n):
        z=H.astype(complex); z[j]+=1e-30j; J[:,j]=F(z,o).imag/1e-30
    return J
def guess(k,):
    def f(x,y):
        H,P,G,lg=y  # P=int H, G=int g, lg=log g
        hb,gb=P/x,G/x; g=np.exp(lg); th=H-hb
        return [((g-gb)*th/(2*x)-k)/(x-gb/2),H,g,th*th/x]
    e=1e-4
    ev=lambda x,y: y[2]/x-2*x-0.06; ev.terminal=True
    return solve_ivp(f,[e,3],[2*k*e,k*e*e,e,k*k*e*e/2],rtol=1e-11,atol=1e-13,dense_output=True,events=ev)
def solve(k,N,m=1.04):
    s=guess(k); xe=s.t[-1]; xs=np.linspace(1e-3,xe,300)
    p=C.Chebyshev.fit(xs,s.sol(xs)[0],10); gb=lambda x:s.sol(x)[2]/x
    a,b=xs[200],xe; xc=xe+(gb(xe)-2*xe)/(2-(gb(xe)-gb(xe-1e-2))/1e-2)
    o=ops(N,m*xc); x=o[0]; H=p(x)-p(0)
    for it in range(30):
        R=np.r_[F(H,o)-k,H[0]]; J=np.zeros((N+2,N+2)); J[:-1,:-1]=jac(H,o); J[:-1,-1]=-1; J[-1,0]=1
        d=np.linalg.solve(J,-R); H=H+d[:-1]; k+=d[-1]
        if abs(d).max()<1e-12: break
    return H,k,o,it,abs(F(H,o)-k).max()
if __name__=="__main__":
    for k2 in (1/3,.5761,.6969,.7656):
        for N in (28,40,52):
            H,k,o,it,res=solve(k2**.5,N)
            x,D,I,A=o; th,q,g,gb=fields(H,o); a=g/gb-1
            i=np.argmin(abs(gb/2-x)); K=k*k
            ev=np.linalg.eigvals(jac(H,o)); ev=ev[np.argsort(-ev.real)]
            # w-law: dw/dlog r |_v = w(1-2a) - th((1+a)th^2-3a); state: H=kT+H0(x), dlogr/dT=-gb/(2x)
            w=x*(D@H); wT=(x-gb/2)*(D@w); lhs=wT[1:]; rhs=-(gb[1:]/(2*x[1:]))*(w*(1-2*a)-th*((1+a)*th**2-3*a))[1:]
            print(f"k2={K:.8f} N={N} it={it} res={res:.1e} wlaw={abs(lhs-rhs).max():.1e} a_C~{a[i]:.4f}",
                  "top:",np.round(ev[:5],4),"ess rates kappa-j(1-kappa):",[round(K-j*(1-K),3) for j in range(4)],flush=True)
