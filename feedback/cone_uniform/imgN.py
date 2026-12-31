"""Same cone type as img.py in the mass-gradient variable N=d(x m)/dx=2 theta tau-a m, m=delta log(1+a)=J N (times the sign of theta_C, so that theta_C*tau>0 corresponds to N>0):
K_N(kap;m1,M1,al,be) = { m1 JN<=N<=M1 JN for x>=x0 ; al (x/x0) JN(x0)<=N<=be (x/x0) JN(x0) for x<x0 }, x0=kap*rc(t0), t0=argmin rc+delta.
usage: keys m1:M1:al:be deltas kaps k   (M1 or be may be large)"""
from img import *; from nodes import Rm
class CN(C):
    def setN(c,i):
        s=c.s; m=Rm(s,i); a=s.G[i]/s.B[i]-1; c.Nop=np.sign(s.th[i][-1])*(2*s.th[i][:,None]*s.Th-a[:,None]*m); return c.Nop
    def image(c,Q,x0,K,fine=True):
        m,M,al,be=K; X=c.X; wc=(X[X<x0]/x0)[:,None]; P=c.po[:,c.ix]*X; T=c.Nop; f=T@P; j=c.J@f; e0=c.s.o.ev(np.array([x0]))[0]; e=e0@j; t=f[c.ix]; jj=j[c.ix]; o=X>=x0
        A=np.vstack([(t[o]-m*jj[o])/X[o][:,None],(M*jj[o]-t[o])/X[o][:,None],be*wc*e-t[~o],t[~o]-al*wc*e]); A/=abs(A).max(1)[:,None]; one=c.s.mean@f
        lp=lambda g,nr:linprog(g,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=nr[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs')
        T2=T@Q@P; J2=c.J@T2; ev,xs=(c.ev,c.xs) if fine else (np.eye(c.s.nx)[c.ix],X); T2x,J2x=ev@T2,ev@J2; e2=e0@J2; r=lp(c.s.mean@T2,one); g=r.fun if r.status==0 else np.nan
        if not lp(e2,one).fun>0: return g,None
        q=lambda f,nr:(lambda r:r.fun if r.status==0 else (-np.inf if r.status==3 else np.nan))(lp(f,nr)); oo=xs>=x0
        if min(lp(J2x[a],one).fun for a in np.where(oo)[0][::6])<=0: return g,None
        return g,(np.array([(xs[a],q(T2x[a],J2x[a]),-q(-T2x[a],J2x[a])) for a in np.where(oo)[0]]),np.array([(xs[a],q(T2x[a],e2)*x0/xs[a],-q(-T2x[a],e2)*x0/xs[a]) for a in np.where(~oo)[0]]))
def mode(c,i,x0):
    Q=c.map(i); w,V=np.linalg.eig(Q); r=c.Nop@V[:,w.real.argmax()].real; r*=np.sign(c.s.mean@r); j=c.J@r; e=(c.s.o.ev(np.array([x0]))@j)[0]; o=c.xs>=x0; a,b=c.ev@r,c.ev@j; return (a/b)[o].min(),(a/b)[o].max(),(a[~o]/e/c.xs[~o]*x0).min(),(a[~o]/e/c.xs[~o]*x0).max()
if __name__=='__main__':
    K=tuple(float(q) for q in sys.argv[2].split(':')); ds=[float(q) for q in sys.argv[3].split(',')]; ks=[float(q) for q in sys.argv[4].split(',')]; kk=int(sys.argv[5]) if len(sys.argv)>5 else 1
    for key in sys.argv[1].split(','):
        c=CN(key); print('case',key,'H %.3f'%c.H,'K_N',K,flush=True)
        for d in ds:
            i=c.ph(d); c.setN(i)
            for kap in ks:
                x0=kap*c.rc[i]
                if x0>.9: continue
                print('  delta %.2f kap %.2f x0 %.4f | mode: %.3f %.3f %.3f %.3f | '%(d,kap,x0,*mode(c,i,x0))+(show(c,i,x0,K,kk)[2] if K[1]>0 else ''),flush=True)
