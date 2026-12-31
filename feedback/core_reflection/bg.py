"""Background inequalities of the core theorem. e=sign of theta_C; sg=x h_x, th=h-hbar, tp=x th_x=sg-th, a=g/gbar-1.
J1=(1+a)th^2-a ; J2=e(2 sg-3 th+th^3) ; J3=e*Ch, Ch=(a-1)(sg+a th)+x sg_x+a tp+(1+a)(th^2-a)th   (x^2/B d/dx[(B/x)(sg+a th)])
kernel (integral form): T(x,y)=3 J1+(1+a)J2*I(x,y)+e Ch*(x/y) int_y^x (1+a) m_y ds/s, I=(1/gbar(x)) int_y^x 2 e th gbar ds/s, m_y(s)=(y/s) I(s,y).
Prints for each time after argmin rc: min over x<=1 of each, and min of T, with the places."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from label import *
def fields(c,i,n=500,xmin=None,xm=1.):
    s=c.s; x=np.geomspace(xmin or .03*c.rc[i],xm,n); ev=s.o.ev(x); th=ev@s.th[i]; B=ev@s.B[i]; a=ev@(s.G[i]/s.B[i]-1)
    hx=s.o.D@s.hs[i]; sg=x*(ev@hx); sgx=ev@(s.o.D@(s.x*hx)); e=np.sign(s.th[i][-1]); tp=sg-th
    Ch=(a-1)*(sg+a*th)+x*sgx+a*tp+(1+a)*(th*th-a)*th
    return x,th*e,a,B,sg*e,tp*e,Ch*e
def cum(l,f): return np.concatenate([[0],np.cumsum(.5*(f[1:]+f[:-1])*np.diff(l))])
def kern(x,th,a,B,sg,tp,Ch):
    l=np.log(x); A=cum(l,2*th*B); J1=(1+a)*th**2-a; J2=2*sg-3*th+th**3; n=len(x); I=(A[:,None]-A[None])/B[:,None]
    F=np.stack([cum(l,(1+a)*A/B/x),cum(l,(1+a)/B/x)]); Z=(F[0][:,None]-F[0][None])-A[None]*(F[1][:,None]-F[1][None])
    T=3*J1[:,None]+((1+a)*J2)[:,None]*I+Ch[:,None]*x[:,None]*Z; T[np.triu_indices(n)]=np.nan; return T,I,Z*x[:,None]
if __name__=='__main__':
    for key in sys.argv[1].split(','):
        c=CN(key); print('sol',key,'H %.3f'%c.H)
        for d in np.arange(-.6,c.H-.6,c.H/16):
            i=c.ph(d); x,th,a,B,sg,tp,Ch=f=fields(c,i); T,_,_=kern(*f); k=np.nanargmin(np.nanmin(np.where(np.isnan(T),9e9,T),1)); J1=(1+a)*th**2-a; J2=2*sg-3*th+th**3; g=lambda q:'%+.3f(%.3f)'%(q.min(),x[q.argmin()])
            bad=np.nanmin(np.where(np.isnan(T),9e9,T),1)<0; 
            print(' d %+.2f rc %.4f thC %+.2f | min th %s | J1/th^2 %s J2/th %s Ch/th %s | T/th^2.. min %.3f at %.4f; bad x-range %s'%(d,c.rc[i],th[-1]*np.sign(c.s.th[i][-1]),g(th),g(J1/th**2),g(J2/th),g(Ch/th),np.nanmin(T),x[k],'none' if not bad.any() else '%.4f-%.4f (%d%%)'%(x[bad][0],x[bad][-1],100*bad.mean())),flush=True)
