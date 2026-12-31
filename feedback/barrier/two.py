"""S2/2 = half the time mean of the sum of the two largest eigenvalues of the symmetric part of the full linearized flow in the energy int q gamma Theta^2 dx.
At most one multiplier has rate above S2/2. Ritz space: W in cubic B-splines in xi, knot spacing D (refined). q=exp(polynomial in x + c*xi, optionally with period-H harmonics)."""
from cases import *; from scipy.linalg import eigh,cholesky,solve_triangular; from scipy.interpolate import BSpline; from scipy.optimize import minimize; from multiprocessing import Pool
def basis(xi,Dl,X):
    n=int(X/Dl); k=np.r_[[0]*3,np.arange(n+1)*Dl,[n*Dl]*3]; m=len(k)-4; return np.array([np.nan_to_num(BSpline(k,np.eye(m)[j],3,extrapolate=False)(xi)) for j in range(m-3)]).T
class Two:
    def __init__(s,b,Dl,X=8.,nt=12):
        s.b=b; x,e,xi=b.x,b.e,b.G.xi; V=basis(xi,Dl,X); T=x[:,None]*b.E1; s.TV=T@V; s.I=b.C[-1]*e; s.J=[]; h=1e-3; s.x,s.xi=x,xi
        s.t=[b.t0+(k+.5)*b.H/nt for k in range(nt)]
        for t in s.t:
            A,B,M,c=b.L(t,parts=True); s.J.append((c['gam'],(np.log(b.co(t+h)['gam'])-np.log(b.co(t-h)['gam']))/2/h,T@((A+B+M)@V)))
    def lq(s,p,t):
        p=np.asarray(p,float); f=[s.x,s.x**2,s.xi/(1+.05*s.xi)]; w=2*np.pi/s.b.H; r=0;d=0
        for j in range(len(p)):
            k=j//3; g=f[j%3]; r=r+p[j]*g*(1 if k==0 else np.cos(w*t) if k==1 else np.sin(w*t)); d=d+p[j]*g*(0 if k==0 else -w*np.sin(w*t) if k==1 else w*np.cos(w*t))
        return r,d
    def S(s,p,n=2):
        R=[]
        for t,(g,lg,LV) in zip(s.t,s.J):
            q,dq=s.lq(p,t) if len(p) else (0.,0.); w=s.I*g*np.exp(q); G=s.TV.T@(w[:,None]*s.TV); A=s.TV.T@(w[:,None]*LV); A=(A+A.T)/2+.5*s.TV.T@((w*(lg+dq))[:,None]*s.TV); R.append(eigh(A,G,eigvals_only=True)[::-1][:4])
        return np.array(R).mean(0)
    def val(s,p): 
        if len(p)>2 and p[2]<-.9: return 1e3
        try: r=s.S(p); return (r[0]+r[1])/2
        except Exception: return 1e3
if __name__=='__main__':
    for nm in ('path 1','path 0.8'):
        for d,Dl in ((.05,.4),(.05,.2),(.025,.4),(.025,.2),(.025,.1),(.0125,.1)):
            b=make(nm,10.,d); T=Two(b,Dl,nt=8); print(nm,d,Dl,np.round(T.S([]),3),'half sum',round(T.val([]),3),flush=True)
