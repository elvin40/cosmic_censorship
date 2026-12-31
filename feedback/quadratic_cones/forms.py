"""Exact quadratic forms for p=d_x(delta h), label of the center, on the element nodes. Transport enters only through the multiplication operator j (integration by parts), so no discrete d_x acts on the perturbation.
<p,q>=int w p q dx.  d/dt <p,p> = 2<p,(j+K)p>,  j=(3/2)aB/x-1/2+(1/2)(w_t-(B-x)w_x)/w.   Quotient by E=V_x (exact solution up to a factor)."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]
import numpy as np, state; F=D+'/..'
# name: file, time steps, elements, nodes per element, eps
G={'1':('../../center_tools/st/s1B',120,10,12,.05),'1f':('../../center_tools/st/s1B',240,16,12,.05),'2':('s2B',160,18,11,.02),'2f':('s2B',320,28,12,.02),'3':('s3B',240,24,11,.01),'3f':('s3B',480,34,12,.01),'4':('s4C',320,30,11,.006),'5':('s5B',400,36,11,.003),'5f':('s5B',600,48,12,.003),
   '32':('d32B',320,20,11,.03),'21':('d21B',200,18,11,.04),'51':('d51B',240,18,11,.04),'61':('d61B',240,18,11,.04),'31':('d31B',240,18,11,.04),'41':('d41B',240,18,11,.04),'6':('t6c',480,44,11,.0012),'7':('y7',560,50,11,.0005),
   '2A':('s2A',160,18,11,.02),'3A':('s3A',240,24,11,.01),'4B':('s4B',320,30,11,.006),'5A':('s5A',400,36,11,.003)}   # A: second backgrounds; 6, 7: approximate
class Bg:
    def __init__(b,nm,g=None):
        if nm in G:
            f,n,ne,k,eps=g or G[nm]; c=state.St(f,n=n,ne=ne,k=k,eps=eps); b.at,b.o,b.H,b.n,b.sg,b.rc=c.at,c.s.o,c.H,n,c.sg0,c.rc
        else: b.loop(nm)
        o=b.o; b.nm=nm; b.x=o.x; b.dt=b.H/b.n; b.N=len(b.x); b.Q=o.I[-1].copy(); b.xi=o.xi; b.Th=np.eye(b.N)-o.A
        T=1e-3*b.H/b.n; b.e=2e-3
    def loop(b,nm):
        import full
        if nm=='k13':
            sys.path[:0]=[F+'/cone_from_equation']; from kernel import selfsim
            b.o=o=full.S(9,12,12,.3,X1=1.); x,th,a,B,sg=selfsim(1/3); hx=sg/x; P=np.polynomial.Chebyshev.fit(np.r_[0,x[:-5]],np.r_[hx[0],hx[:-5]],24,domain=[0,1]); h=P.integ()(o.x); b.at=lambda s:np.repeat((h-h[0])[None],len(np.atleast_1d(s)),0); b.H,b.n,b.sg=2.,8,1.; b.rc=np.full(8,o.fields(b.at(0.))[2][0,0])
        else:                                                        # controls: loops that do not solve the field equation
            sys.path[:0]=[F+'/domination']; import loops; b.H=loops.H; b.n=120; b.sg=-1.; g=loops.Grid(4,14,4); b.o=g.o
            def at(s):
                g.tm=np.atleast_1d(s); g.h0=np.real(np.exp(1j*np.pi*np.outer(g.tm,loops.kf))@loops.cf)@loops.Ch.chebvander(2*g.o.x-1,loops.nx0-1).T
                if nm.startswith('amp'): return float(nm[3:])*g.h0
                f,q={'loop3':(F+'/domination/data/loop3.npz',(28,12)),'loopb':(F+'/cone_from_equation/data/loopb_-1.npz',None)}[nm]; p=np.load(f)['p']; return g.h0+g.basis(p,*(q or (len(p)//24,12)))
            b.at=at; B0=np.array([b.o.fields(at(i/b.n))[2][0,0] for i in range(b.n)]); t=np.arange(b.n)*b.H/b.n; w=B0*np.exp(-t)*b.H/b.n; I=np.r_[0,np.cumsum(w)]; b.rc=(I[-1]/(1-np.exp(-b.H))-I[:-1])*np.exp(t)
    def f(b,s):
        """fields and the memory operator K on the nodes at time s*H (0<=s<1)"""
        o=b.o; x=b.x; xi=b.xi; h=b.at(np.array([s%1.]))[0]; th,Gg,B=(q[0] for q in o.fields(h[None])); a=Gg/B-1; hx=o.D@h; sg=x*hx; V=B*hx+a*B*th*xi; Vx=o.D@V; W=B*xi
        tau=b.Th@o.I; m=((xi/B)[:,None]*o.I)@((2*th*B)[:,None]*tau); be=o.I@(((1+a)*xi)[:,None]*m); R=W*(1+a)*th; Rx=xi*W*(1+a)*((a-1)*th+(th*th-a)*th+sg-th)
        ct=xi*W*((1+a)*th**2-2*a)-a*W*xi+2*R*th*xi; cm=Rx-R*(1+a)*xi+V*(1+a)*xi; K=ct[:,None]*tau+cm[:,None]*m+Vx[:,None]*be; K[0]=0
        rc=np.interp((s%1.)*b.n,np.arange(b.n+1),np.r_[b.rc[:b.n],b.rc[0]]); return dict(h=h,hx=hx,th=th,a=a,B=B,V=V,Vx=Vx,K=K,W=W,rc=rc,rcd=rc-B[0],m=m,tau=tau,be=be)
    def Lp(b,f): x=b.x; B=f['B']; return (B-x)[:,None]*np.where((B-x>=0)[:,None],b.o.D,b.o.DL)+np.diag(2*f['a']*f['W']-1)+f['K']
def weight(b,f,q):
    """w=x^a1 (X^2/(1+X^2))^((a0-a1)/2) (1-x+e)^be, X=x/(g rho_c); q=(a0,a1,g,be,e). returns w, d log w/dt, d log w/dx (x=0 excluded; w=0 at x=1 if e=0<be)"""
    a0,a1,g,be,e=q; x=b.x[1:]; X=x/f['rc']/g; c=1-x; c[-1]=0.; dl=(a0-a1)/(1+X*X); w=x**a1*(X*X/(1+X*X))**((a0-a1)/2)*((c+e)**be if be else 1.); return w,-f['rcd']/f['rc']*dl,(dl+a1)/x-(be/np.maximum(c+e,1e-300) if be else 0)
