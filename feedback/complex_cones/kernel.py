"""Task 2b on the stored backgrounds. Kernels of the generator at complex time t=t0+i*eta, x and w real.
p=d_x(delta h), label of the center: p_t=(B-x)p_x+(2aB/x-1)p+(B/x^3)int_0^x w kp(x,w) p(w)dw  (POSITIVE_SPLIT (1.1)).
N=2 theta tau-a m, label of C:       D N=(B/x)[(2a-kappa/theta)N+int_0^1 kN(x,w) N(w) dw/x]   (derived in the report).
1. check of the N equation at real time; 2. change of arg d_C(t) over a half period at height eta; 3. sector angle of the full kernels and the budget b=int sup_x int(|K|-Re K)dw dt.
usage: kernel.py check|scan names"""
from bg import *; from scipy.interpolate import CubicSpline
class Ker:
    def __init__(q,o,g=3):
        q.o=o; x=o.x; z,w=np.polynomial.legendre.leggauss(g); d=np.diff(x); q.w=(x[:-1,None]+d[:,None]*(1+z)/2).ravel(); q.g=(d[:,None]*w/2).ravel(); q.E=o.ev(q.w); q.n=len(x); q.M=(np.arange(q.n)[:,None]*g>np.arange(len(q.w))[None])[1:]
        q.y=np.r_[x[1:],q.w]; q.s=np.argsort(q.y); q.inv=np.argsort(q.s); q.ly=np.log(q.y[q.s])
    def f(q,h):
        o=q.o; th,G,B=(v[0] for v in o.fields(h[None])); a=G/B-1; kap=(o.I@(B*th*o.xi))/B; return dict(th=th,B=B,a=a,kap=kap,hx=o.D@h,G=G)
    def prim(q,v): F=CubicSpline(q.ly,(v*q.y)[q.s]); return F.antiderivative()(q.ly)[q.inv]      # int v dy on nodes 1.. and points w
    def full(q,v): return np.r_[v[1:],q.E@v]
    def p(q,h):
        o=q.o; F=q.f(h); th,B,a,G,hx=(F[k] for k in('th','B','a','G','hx')); x=o.x; n=q.n-1; V=B*hx+(G-B)*th*o.xi; Vx=o.D@V; I=o.I@(2*th*B*o.xi); Fa,FB,FI=(q.full(v) for v in(a,B,I)); g=(1+Fa)/(q.y**2*FB); P1=q.prim(g*FI); P0=q.prim(g); Iw=FI[None,n:]; X=x[1:,None]
        mh=(I[1:,None]-Iw)/B[1:,None]; Mh=X*((P1[:n,None]-P1[None,n:])-Iw*(P0[:n,None]-P0[None,n:])); c1=3*((1+a)*th**2-a); c2=(1+a)*(2*x*hx-3*th+th**3); Q=x*x/B*Vx
        return (c1[1:,None]+c2[1:,None]*mh+Q[1:,None]*Mh)*q.M,(B[1:]/x[1:]**3)[:,None]*q.w*q.g,F            # kernel, measure
    def N(q,h):
        o=q.o; F=q.f(h); th,B,a,kap,hx=(F[k] for k in('th','B','a','kap','hx')); x=o.x; n=q.n-1; X=x[1:,None]; Tt=x*hx-th+a*th-kap; P2=th**2-kap**2; t1=q.full(th*o.xi+np.r_[hx[0]/2,np.zeros(n)]*1.)*q.y; A,BB,K=(q.full(v) for v in(a,B,kap))
        cm=(1+a)*(2*th**2-2*a+kap**2)+a*(2*a-np.r_[0,kap[1:]/th[1:]]); ck=2*a*kap-2*th; cl=a*P2-2*th*Tt; g=q.prim(BB*(A/(2*t1)-(1+A)*K)/q.y**2); l=q.prim((1+A)/q.y**2); l1=l[n-1]      # x_n=1 is the last node
        k=cm[1:,None]*q.M+ck[1:,None]*X/B[1:,None]*(BB[None,n:]/(2*t1[None,n:]*q.w)+(g[:n,None]-g[None,n:]))*q.M+cl[1:,None]*X*(l1-np.where(q.M,l[:n,None],l[None,n:]))
        return k,(B[1:]/x[1:]**2)[:,None]*q.g,F
def check(nm):
    b=Bg(nm); o=b.o; q=Ker(o); x=o.x; r=[]
    def Nop(h,psi):
        th,G,B=(v[0] for v in o.fields(h[None])); tau=psi-o.A@psi; Ga=o.I@(2*th*o.xi*tau); m=Ga-(o.A@(G*Ga))/B; return 2*th*tau-(G/B-1)*m
    for s in np.arange(.03,1,.1):
        h=b.at(s)[0].real; f,J=o.rhs(h[None],True); psi=np.cos(3*x)+x; e=1e-5; dN=(Nop(h+e*f[0],psi+e*J[0]@psi)-Nop(h-e*f[0],psi-e*J[0]@psi))/2/e; N=Nop(h,psi); k,M,F=q.N(h); B=F['B']; L=dN-(B-x)*(o.D@N); R=(B[1:]/x[1:])*(2*F['a'][1:]-F['kap'][1:]/F['th'][1:])*N[1:]+(k*M)@(q.E@N); z=x[1:]>.2; r.append(abs(L[1:]-R)[z].max()/abs(L[1:])[z].max())
    print('check of the N equation,',nm,'relative difference at 10 phases: median %.1e max %.1e'%(np.median(r),max(r)))
def scan(nm,etas,nt=160):
    b=Bg(nm); K=int(np.sum((abs(b.c).max(1)>1e-10)&(b.k>0))*2+1); b.trunc(K); q=Ker(b.o); H=b.H; tt,rc=b.rhoc(nt); x=b.x[1:]; print('== %s H %.4f, Fourier modes up to %d'%(nm,H,K))
    s=np.linspace(0,1,4001); E=[]
    for e in etas:
        h=b.at(s+1j*e/H); th,G,B=b.o.fields(h); a=G[:,-1]-1; t=th[:,-1]; kp=(b.o.I[-1]*b.o.xi*B)@np.ones(b.nx)*0; kap=np.einsum('tj,j->t',B*th*b.o.xi,b.o.I[-1]); d=[(1+a)*t*t-a,(1+a)*(2*t*t+kap**2)-2*a-1]; 
        if e==0: print('  real time: d_p at C in [%.3f,%.3f], sign changes %d; d_N at C in [%.3f,%.3f], sign changes %d; d_p at x=.25rho_c minimum of d_p/x^2*rho_c^2 %.3f'%(d[0].real.min(),d[0].real.max(),(np.diff(np.sign(d[0].real))!=0).sum(),d[1].real.min(),d[1].real.max(),(np.diff(np.sign(d[1].real))!=0).sum(),min((((1+G[i]/B[i]-1)*th[i]**2-(G[i]/B[i]-1)).real[1:]/b.x[1:]**2)[0]*rc.min()**2 for i in range(0,4001,20))))
        w=[np.unwrap(np.angle(v)) for v in d]; E.append((e,*[round(float(v[-1]-v[0])/np.pi,3) for v in w],round(float(np.abs(np.diff(w[0])).max())/np.pi,2)))
    print('  change of the argument over one half period (units of pi) of d_p, d_N at C, by height eta (last: largest step):',E)
    for e in etas:
        A=np.zeros((nt,2)); S=np.zeros((nt,2)); L=np.zeros((nt,2))
        for i in range(nt):
            h=b.at((i+.5)/nt+1j*e/H)[0]; h=h if e else h.real
            for j,f in enumerate((q.p,q.N)):
                k,M,F=f(h); W=(lambda y:1. if j==0 else (y/rc[i])**2/(1+(y/rc[i])**2)); C=k*M*W(q.w)/(W(x)[:,None] if j else 1.); v=x>.02*rc[i]; ac=abs(C); big=ac>1e-3*ac.sum(1).max()/len(q.w)*0+1e-6*ac.max(1)[:,None]; ang=np.where(big,abs(np.angle(C)),0)[v]; A[i,j]=ang.max(); d=(ac-C.real).sum(1)[v]; S[i,j]=d.max(); L[i,j]=(ac.sum(1)[v]).max()
        dt=H/nt; print('  eta %.3f | p: phases with max|arg K|<90deg: %.2f, max angle %.0f deg, budget b %.1f (sup of |K| integrated %.1f) | N: %.2f, %.0f deg, b %.1f (%.1f)'%(e,(A[:,0]<np.pi/2).mean(),np.degrees(A[:,0].max()),S[:,0].sum()*dt,L[:,0].sum()*dt,(A[:,1]<np.pi/2).mean(),np.degrees(A[:,1].max()),S[:,1].sum()*dt,L[:,1].sum()*dt),flush=True)
if __name__=='__main__':
    for nm in sys.argv[2:]:
        if sys.argv[1]=='check': check(nm)
        else: scan(nm,[0,.03,.06,.09,.12] if nm in('s1','s1B','half','loopb','loop3') else [0,.01,.02,.03,.04,.05,.06])
