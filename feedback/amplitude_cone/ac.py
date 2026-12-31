"""Shared. Frame t=-log r_c, x=r/r_c. h_t=F(h)=T h, T f=(gam-x)f_x+p(f-avg f), L=F'(h)=T+M, S=L h-F(h)=M h=gamdot h_x+pdot theta.
Quotient by translation v=h_u|_r. All identities of the report are evaluated here from the background only."""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
HH=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HH,HH+'/../review_structural']
from rs import *
def fields(o,h):
    b,g,gb=o.geo(h); lg=o.J@(o.x*b*b); gam=gb/gb[-1]; m=g/gb-1; p=o.D@gam
    # amplitude derivative: d log g=2 log g ; mdot=2(1+m)/(x gb) int gb theta^2 ; gamdot=-gam int_x^1 mdot/y ; mdot/y computed regularly
    mdoy=2*(1+m)/gb*(o.A@(o.x*gb*b*b)) if 0 else None
    gbd=o.A@(2*g*lg); gamd=gbd/gb[-1]-gam*gbd[-1]/gb[-1]; md=2*(1+m)*(lg-gbd/(2*gb)); return dict(b=b,g=g,gb=gb,gam=gam,m=m,p=p,gamd=gamd,pd=o.D@gamd,md=md,th=o.x*b)
def ops(o,h):
    f=fields(o,h); x=o.x; I=np.eye(o.N); T=(f['gam']-x)[:,None]*o.D+f['p'][:,None]*(I-o.A)
    dg=f['g'][:,None]*(o.J@(2*f['th'][:,None]*o.B)); dgb=o.A@dg; gb1=f['gb'][-1]; dgam=dgb/gb1-np.outer(f['gam'],dgb[-1])/gb1
    M=(o.D@h)[:,None]*dgam+f['th'][:,None]*(o.D@dgam); S=f['gamd']*(o.D@h)+f['pd']*f['th']; return T,M,S,f
def gram(o,w): Q=factor(o,w); return Q.T@Q
def basis(o,N,ker,deg):
    V=np.polynomial.chebyshev.chebvander(2*o.x-1,deg)[:,1:]; K=[]
    for k in ker:
        for q in K: k=k-q*(q@N@k)
        K.append(k/np.sqrt(k@N@k))
    for _ in range(2):
        for q in K: V=V-np.outer(q,q@N@V)
    e,U=np.linalg.eigh(V.T@N@V); ok=e>1e-11*e[-1]; return V@U[:,ok]/np.sqrt(e[ok]),K
def numbers(o,h,w,deg=20,quot=True):
    T,M,S,f=ops(o,h); L=T+M; N=gram(o,w); v=hu_(o,h); Z,K=basis(o,N,([v] if quot else [])+[h],deg); e=K[-1]; nh=e@N@h; pv=lambda y:y-(K[0]*(K[0]@N@y) if quot else 0)
    hh=e*nh; Sq=pv(S); s=e@N@L@e; a1=e@N@S/nh; tau=np.sqrt(max(0,Sq@N@Sq-(e@N@Sq)**2))/nh     # a1=<h,S>/N(h)
    B=Z.T@N@L@Z; B=(B+B.T)/2; beta=np.linalg.eigvalsh(B)[-1]
    # d<e,f>=(<Lh-S,.>+<h,L.>)/nh on Z ; Lh^=hh' + S mod v
    l=((L@hh-S)@N@Z+hh@N@L@Z)/nh; Sv=(Z.T@N@S)/nh; return dict(s=s,a1=a1,tau=tau,sig=np.linalg.norm(l),beta=beta,L=L,S=S,B=B,l=l,Sv=Sv,nh=nh,N=N,e=e,Z=Z,f=f,T=T,M=M,cos=(e@N@h)/np.sqrt(h@N@h))
WS={'x(1-x)':YQ*(1-YQ),'x2(1-x)':YQ**2*(1-YQ),'author':W}
def inst(d,cs):                                  # max margin of q'-2s q over s
    from scipy.optimize import minimize_scalar
    n=len(d['l']); r=[]
    for c in cs:
        def f(z):
            # q=a^2(1-c2)-c2|g|^2 ; a'=s a+l g ; g'=Sv a+B g
            c2=c*c; A=np.zeros((n+1,n+1)); A[0,0]=2*(1-c2)*(d['s']-z); A[0,1:]=A[1:,0]=(1-c2)*d['l']-c2*d['Sv']; A[1:,1:]=-2*c2*(d['B']-z*np.eye(n)); return -np.linalg.eigvalsh(A)[0]
        q=minimize_scalar(f,bounds=(-20,40),method='bounded'); r.append((-q.fun,c,q.x))
    return r
