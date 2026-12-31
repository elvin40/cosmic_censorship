"""Sign of the evolution kernel for S = e*(2 th x d_x psi + lam(X) N), X=x/rc(t), central label (b=int_0^x (1+a) m dy/y).
D S = (local)*S + int K(x,y) S(y) dy, D=d_t-(B-x)d_x. Returns K (lower triangular) from exact background formulas on a log grid. Cooperative = K>=0.
usage: keys deltas "x1,x2,Lam" ...   lam = Lam*smoothstep((log X-x1)/(x2-x1))"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from bg import *
def V(l,w):                          # Volterra trapezoid matrix: (Vf)(x)=int_{l0}^x w f dl  (f=O(x) below the grid: small)
    n=len(l); h=np.diff(l); M=np.zeros((n,n)); 
    for k in range(1,n): M[k]=M[k-1]; M[k,k-1]+=h[k-1]/2*w[k-1]; M[k,k]+=h[k-1]/2*w[k]
    return M
def coop(c,i,lam,n=260,xm=1.,xmin=None):
    s=c.s; x,th,a,B,sg,tp,Ch=fields(c,i,n,xmin,xm); l=np.log(x); e=np.sign(s.th[i][-1]); z=s.o.ev(x)@zeta(s,i)*e; rc=c.rc[i]; B0=s.B[i][0]; X=np.log(x/rc)
    I=np.eye(n); d=lambda f:f[:,None]
    # unknown u=x psi_x on grid; tau=(1/x)int u dy = (1/x) int x u dl ; center part: u~x => add x0*u0/2
    x0=x[0]; J=V(l,x)/d(x); J[:,0]+=x0/2/x          # average operator, exact for u~x below grid
    tau=J; m=V(l,2*th*B)@tau/d(B); m+=np.outer(1/B, th[0]*B[0]*tau[0])      # below grid 2 th tau B ~ x^2: int = f/2
    N=2*d(th)*tau-d(a)*m; Z=-V(l,B)@(tau+d((1+a)*z)*m)/d(B); Z-=np.outer(B[0]/B,tau[0]); b=V(l,1+a)@m+.5*m[0]
    L,dL=lam(X); DX=-B/x+B0/rc; J1=(1+a)*th**2-a; J2=2*sg-3*th+th**3
    Du=d(2*a-1)*I+3*d(J1)*tau+d((1+a)*J2)*m+d(Ch)*b
    A=(1+a)*(2*th**2+z**2)-1-2*a; C=a*(th**2+z**2)+2*th*(tp+z)
    DN_=d(A)*m+d(C)*b+d(2*a)*N+d(z/th)*N+2*d(th+a*z)*Z+d((th+a*z)/th)*m
    S=2*d(th)*I+d(L)*N; DS=2*d(a*th+z)*I+2*d(th)*Du+d(dL*DX*x/B)*N+d(L)*DN_
    K=np.linalg.solve(S.T,DS.T).T; return x,K,dict(th=th,a=a,B=B,z=z,X=X,S=S,N=N,m=m,DS=DS,Ch=Ch,J1=J1,J2=J2,C=C,A=A)
def zeta(s,i):                       # zeta from z' : x z_x=-th-a z, (B z)_x=-B th/x
    o=s.o; f=-(s.B[i]*s.th[i])*o.xi; return (o.I@f)/s.B[i] if o.I.shape[0]==len(f) else None
def step(x1,x2,Lm):
    def f(X): t=np.clip((X-x1)/(x2-x1),0,1); return Lm*t*t*(3-2*t),Lm*6*t*(1-t)/(x2-x1)
    return f
def report(x,K,q,X):
    n=len(x); M=K.copy(); M[np.triu_indices(n,-1)]=0; h=np.gradient(np.log(x)); M=M/h[None,:]; M[:,0]=0       # density in log y; drop the diagonal band (local terms)
    bad=M.min(1)<-1e-3; j=M.min(1).argmin(); return ('cooperative' if not bad.any() else 'neg from X=%.2f to %.2f'%(np.exp(X[bad][0]),np.exp(X[bad][-1])))+' min %.3f at X=%.2f, Y=%.2f'%(M.min(),np.exp(X[j]),np.exp(X[M[j].argmin()]))
if __name__=='__main__':
    lams=[tuple(float(v) for v in q.split(',')) for q in sys.argv[3:]]
    for key in sys.argv[1].split(','):
        c=CN(key)
        for dd in [float(q) for q in sys.argv[2].split(',')]:
            i=c.ph(dd); print('sol',key,'d %.2f rc %.4f'%(dd,c.rc[i]))
            for L in lams:
                x,K,q=coop(c,i,step(*L)); print('   lam',L,report(x,K,q,q['X']),flush=True)
