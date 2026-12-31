"""Exact range of the image of a cone (linear-fractional programs).
K(x0;m,M,al,be) = { m Jt<=t<=M Jt for x>=x0 ; al*Jt(x0)<=t<=be*Jt(x0) for x<x0 }, t=delta theta, J=ball average.
Phase and radius come from the background only: rc(t)=|u|/(2 r_C) (u=central proper time to the tip), t0=argmin rc + delta, x0=kap*rc(t0).
image(...) returns the smallest cone of the same type that contains sg*S^k K, by one LP for each constraint, with the image normalized (Jt=1 at that point)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); sys.path.insert(0,D); from common import *; from nodes import uclock
from scipy.optimize import linprog
CASES={'2':'s2r 200 12 10 .03','2b':'s2a 200 10 12 .03','3':'s3a 300 14 10 .025','3b':'s3a 400 12 12 .025','4':'s4r 400 12 12 .025','4b':'s4r 500 14 10 .025','5':'s5t 500 14 12 .025','1':'s1el 200 9 10 .05'}
class C:
    def __init__(c,key):
        a=CASES.get(key,key).split(); s=c.s=BG(a[0],*map(int,a[1:4]),float(a[4])); c.n=s.m; c.H=s.H; c.E,M=s.maps(1.); w=np.linalg.eigvals(M); w=w[np.argsort(-abs(w))]; c.w=w; c.sg=np.sign(w[0].real); c.T=s.Th; x=s.x; ix=np.argsort(x); c.ix=ix=ix[x[ix]>0]; c.X=x[ix]; c.J=s.o.A; c.po=np.linalg.pinv(np.vstack([c.T,s.mean[None]]))[:,:s.nx]
        c.rc=uclock(s)/2; c.i0=int(np.argmin(c.rc[:-1])); xs=np.sort(np.r_[c.X,.5*(c.X[1:]+c.X[:-1]),c.X[:1]/2]); c.xs=xs; c.ev=s.o.ev(xs)
    def ph(c,delta): return int(round(c.i0+delta/c.H*c.n))%c.n
    def map(c,i,k=1):
        Q=np.eye(c.s.nx)
        for j in range(c.n): Q=c.E[(i+j)%c.n]@Q
        return np.linalg.matrix_power(c.sg*Q/abs(c.w[0]),k)
    def image(c,Q,x0,K,fine=True):
        m,M,al,be=K; X=c.X; P=c.po[:,c.ix]*X; tau=c.T@P; j=c.J@tau; e0=c.s.o.ev(np.array([x0]))[0]; e=e0@j; t=tau[c.ix]; jj=j[c.ix]; o=X>=x0
        A=np.vstack([(t[o]-m*jj[o])/X[o][:,None],(M*jj[o]-t[o])/X[o][:,None],be*e-t[~o],t[~o]-al*e]); A/=abs(A).max(1)[:,None]; one=c.s.mean@tau
        lp=lambda f,nr:linprog(f,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=nr[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs')
        T2=c.T@Q@P; J2=c.J@T2; ev,xs=(c.ev,c.xs) if fine else (np.eye(c.s.nx)[c.ix],X); T2x,J2x=ev@T2,ev@J2; e2=e0@J2; r=lp(c.s.mean@T2,one); g=r.fun if r.status==0 else np.nan
        if not lp(e2,one).fun>0 : return g,None
        q=lambda f,nr:(lambda r:r.fun if r.status==0 else (-np.inf if r.status==3 else np.nan))(lp(f,nr)); oo=xs>=x0
        if min(lp(J2x[a],one).fun for a in np.where(oo)[0][::6])<=0: return g,None
        out=[]
        for a in np.where(oo)[0]: out.append((xs[a],q(T2x[a],J2x[a]),-q(-T2x[a],J2x[a])))
        cr=[(xs[a],q(T2x[a],e2),-q(-T2x[a],e2)) for a in np.where(~oo)[0]]
        return g,(np.array(out),np.array(cr))
def show(c,i,x0,K,k=1,fine=True):
    g,r=c.image(c.map(i,k),x0,K,fine)
    if r is None: return g,None,'gain %.3f image leaves Jt>0'%g
    o,q=r; R=(o[:,1].min(),o[:,2].max(),q[:,1].min(),q[:,2].max()); at=(o[o[:,1].argmin(),0],o[o[:,2].argmax(),0],q[q[:,1].argmin(),0],q[q[:,2].argmax(),0]); ok=R[0]>K[0] and R[1]<K[1] and R[2]>K[2] and R[3]<K[3]
    rate=(k*np.log(abs(c.w[0]))+np.log(g))/(k*c.H) if g>0 else np.nan
    return g,R,'%s gain %.3f rate>=%.2f image: m %.3f(x %.3g) M %.3f(%.3g) al %.3f(%.3g) be %.3f(%.3g)'%('INVARIANT' if ok and g>0 else 'no       ',g,rate,*sum(zip(R,at),()))
if __name__=='__main__':
    K=tuple(float(q) for q in sys.argv[2].split(':')); ds=[float(q) for q in sys.argv[3].split(',')]; ks=[float(q) for q in sys.argv[4].split(',')]; kk=int(sys.argv[5]) if len(sys.argv)>5 else 1
    for key in sys.argv[1].split(','):
        c=C(key); print('case',key,'H %.3f'%c.H,'argmin rc: phase %.3f rc %.4f'%(c.i0/c.n,c.rc[c.i0]),'K',K,flush=True)
        for d in ds:
            i=c.ph(d); r=c.T@np.linalg.eig(c.map(i))[1][:,np.linalg.eigvals(c.map(i)).real.argmax()].real; r*=np.sign(c.s.mean@r); jr=c.J@r
            for kap in ks:
                x0=kap*c.rc[i]; ev=c.ev; o=c.xs>=x0; e=(c.s.o.ev(np.array([x0]))@jr)[0]; tr,jj=ev@r,ev@jr
                print('  delta %.2f kap %.2f x0 %.4f | mode: m %.3f M %.3f al %.3f be %.3f | '%(d,kap,x0,(tr/jj)[o].min(),(tr/jj)[o].max(),(tr[~o]/e).min(),(tr[~o]/e).max())+show(c,i,x0,K,kk)[2],flush=True)
