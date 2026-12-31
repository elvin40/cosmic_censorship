"""Q3, second cone (explicit, background-independent): with F(x)=int_0^x tau, J tau=F/x, tau=delta theta,
 K(x0,c,m,M)={ m J tau<=tau<=M J tau for x>=x0 ;  |tau(x)|<=c J tau(x0) for x<x0 }  (convex, solid, pointed).
Linear programs over K, normalized by J tau(1)=1: is sg*S(t0) K inside K (S=half-period map)? 'inv ratio' = worst margin/size over all constraints of the image (>0 means strictly inside).
gain g=min of J(sg S tau)(1)/J tau(1); K invariant => real multiplier of sign sg with rate>=log(g)/H (Krein-Rutman).
usage: NAME M NE K EPS phases x0:lc:lm:lM,... [sg] (see main)"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *
from scipy.optimize import linprog
nm=sys.argv[1]; m,ne,k=map(int,sys.argv[2:5]); s=BG(nm,m,ne,k,float(sys.argv[5])); ph=[float(q) for q in sys.argv[6].split(',')]; Cs=[tuple(float(z) for z in q.split(':')) for q in sys.argv[7].split(',')]; n=s.m; x=s.x; nx=s.nx; H=s.H; T=s.Th
E,M=s.maps(1.); w=np.linalg.eigvals(M); w=w[np.argsort(-abs(w))]; sg=float(sys.argv[8]) if len(sys.argv)>8 else np.sign(w[0].real); ix=np.argsort(x); ix=ix[x[ix]>0]; X=x[ix]; nn=len(ix)
print(nm,sys.argv[2:6],'H %.4f 1-kappa %.4f'%(H,1-s.kap),'rates',fmt(w[:3],H),'sg',sg,flush=True)
po=np.linalg.pinv(np.vstack([T,s.mean[None]]))[:,:nx]; Pin=po[:,ix]*X; J=s.o.A
def rows(Y,c):                                                                     # constraint rows (>=0) of the field psi=Y u
    x0,cc,ml,Mu=c; t=(T@Y)[ix]/X[:,None]; j=(J@T@Y)[ix]/X[:,None]; e=s.o.ev(np.array([x0]))@J@T@Y; o=X>=x0; i=~o
    return np.vstack([t[o]-ml*j[o],Mu*j[o]-t[o],cc*e-t[i]*X[i][:,None],cc*e+t[i]*X[i][:,None]]),e[0],np.r_[X[o],X[o],X[i],X[i]],np.r_[['L']*o.sum(),['U']*o.sum(),['c']*(2*i.sum())]
def test(Q,c,full=True):
    A,e,xx,lab=rows(Pin,c); B,eb,_,_=rows(sg*Q@Pin,c); one=(s.mean@T@Pin); oneB=sg*(s.mean@T@Q@Pin); cap=1e6
    lp=lambda f:linprog(f,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(-cap,cap),method='highs')
    r=lp(oneB); g=r.fun if r.status==0 else np.nan
    if not g>0: return g,np.nan,'',0.
    bad=[]; worst=np.inf; w_=''
    for f,l,a in zip(B,lab,xx):
        q=lp(f/g); v=q.fun if q.status==0 else np.nan
        if not v>0: bad.append((l,a))
        if v<worst or v!=v: worst=v; w_='%s at x=%.3g'%(l,a)
    return g,worst,w_,len(bad)/len(B)
def member(r,x0):                                                                  # smallest c, largest m, smallest M for which r is in K
    r=r*np.sign(s.mean@r); t_=r[ix]; j=(J@r)[ix]; e=(s.o.ev(np.array([x0]))@J@r)[0]; o=X>=x0; return abs(t_[~o]).max()/e,(t_/j)[o].min(),(t_/j)[o].max(),e
if __name__=='__main__':
    """each case x0:lc:lm:lM : constants c=lc*c_R, m=m_R-lm, M=M_R+lM, loosened from the smallest cone that contains the eigenvector R"""
    for p in ph:
        i=int(p*n); Q=np.eye(nx)
        for j in range(n): Q=E[(i+j)%n]@Q
        Q=sg*Q/abs(w[0]); wq,vq=np.linalg.eig(Q); r=T@vq[:,abs(wq).argmax()].real
        print(' phase %.3f a_C %.2f theta_C %+.2f'%(p,s.a[i],s.th[i][-1]),flush=True)
        for x0,lc,lm,lM in Cs:
            cR,mR,MR,e=member(r,x0); 
            if not(e>0 and mR>0): print('   x0 %g: R not in any cone of this type (J R(x0) %.2g, m %.2g)'%(x0,e,mR)); continue
            c=(x0,lc*cR,max(mR-lm,0),MR+lM); o=[]
            for kp in (1,2):
                g,wm,wl,fb=test(sg*np.linalg.matrix_power(Q,kp),c); o.append('k=%d %s gain/|z1|^k %.3g worst margin %.3g (%s) violated %.0f %%'%(kp,'INVARIANT' if fb==0 and wm>0 else 'no',g,wm,wl,100*fb))
            print('   x0 %g c %.2f m %.2f M %.2f (R: %.2f %.2f %.2f): '%(*c,cR,mR,MR)+' | '.join(o),flush=True)
    print(rss())
