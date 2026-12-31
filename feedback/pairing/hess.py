"""Second variation of K(V;h) in h: smallest generalized eigenvalue of Hess K against Hess K2 (weak field, exact quadratic form) in the span of 16 functions (15 cosines on [0,R] and h itself), at h = x * critical, all rays V on a set of 12. Convexity of K needs >= 0. Usage: hess.py -> hess.log
Also: refinement of the weak-field jump form (7.1), and the sign of the bulk term of identity (A)."""
import ev_lines as EL,dn,numpy as np,scipy.linalg as sl,sys
from multiprocessing import get_context
def hess(v,h,B,e,J):
    n=len(B);K=lambda q:(lambda a:a[2][J] if a[0]==0 else np.full(len(J),np.nan))(dn.run(v,q));K0=K(h);Pp=[K(h+e*b) for b in B];Pm=[K(h-e*b) for b in B];H=np.zeros((len(J),n,n))
    for i in range(n):
        H[:,i,i]=(Pp[i]-2*K0+Pm[i])/e**2
        for j in range(i): H[:,i,j]=H[:,j,i]=(K(h+e*(B[i]+B[j]))-Pp[i]-Pp[j]+2*K0-Pm[i]-Pm[j]+K(h-e*(B[i]+B[j])))/(2*e*e)
    return H,K0
def job(a):
    k,x,N=a;R,f=EL.L()[k];v0=np.linspace(0,R,801);h0=f(v0+1e-300);c=v0[dn.run(v0,h0*EL.thr(v0,h0)*1.001)[1]-1]
    v=dn.grid(R,N,c,1e-2,.5);h=f(v+1e-300);h=h*EL.thr(v,h,1e-10)*x;p=np.abs(h).max();B=np.array([p*np.cos(np.pi*i*v/R) for i in range(1,16)]+[h]);J=np.unique(np.r_[np.linspace(N//4,N-1,8).astype(int),np.searchsorted(v,c*np.array([.9,.97,.999,1.03])).clip(0,N-1)])
    o=[]
    for d in (1e-3*(1-x)**.8,3e-4*(1-x)**.8):
        H,K0=hess(v,h,B,d,J);W,_=hess(v,0*h,B,1e-3/p,J);m=[]
        for q in range(len(J)): w,U=sl.eigh(W[q]);g=w>1e-5*w[-1];T=U[:,g]/np.sqrt(w[g]);m.append(sl.eigvalsh(T.T@H[q]@T) if np.isfinite(H[q]).all() else np.array([np.nan]*2))
        i=int(np.nanargmin([z[0] for z in m]));o.append('min eig %.4f (max %.3g) at V %.3f K %.3g'%(m[i][0],m[i][-1],v[J[i]],K0[i]))
    return '%s s/s* %g N %d v* %.3f: '%(k,x,N,c)+' | half step: '.join(o)
if __name__=='__main__':
    from level import weak
    for N in (500,1000,2000):
        for t in (3e-3,3e-4): v=np.linspace(0,3,N+1);h=EL.L()['control'][1](v+1e-300)*t;print('weak form N',N,'amp',t,'relative difference at V=1,2,3:',['%.2e'%(weak(v,h,V)/dn.run(v,h)[2][int(round(V*N/3))]-1) for V in (1.,2.,3.)],flush=True)
    from pair import S,D
    for k in ('control','rand1','rand3'):
        for x in (.6,.95):
            for N in (400,800):
                R,f=EL.L()[k];v=np.linspace(0,R,N+1);h=f(v+1e-300);h=h*EL.thr(v,h)*x;e=1e-3;b,p,m=[S(v,h*q) for q in (1,1+e,1-e)];rd=(p.A[0]-m.A[0])/(2*e);ph=np.zeros_like(rd)
                for j in range(2,N+1): ph[:j+1,j]=D(b.A[1][:j+1,j],v[:j+1])
                F=np.triu(-4*ph*(b.A[5]-b.A[1])*np.exp(-b.A[4])*rd)*(R/N)**2;kap=(p.A[4]-m.A[4])/(2*e);om=np.triu((p.A[2]-m.A[2])/(2*e)-kap-np.diag(kap)[:,None]);print('bulk term of (A)',k,x,N,'positive part %.5f negative part %.5f'%(F[F>0].sum(),F[F<0].sum()),'| d log Omega^2 range %.3f %.3f'%(om.min(),om.max()),flush=True)
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job,[(k,x,N) for N in (600,1200) for k in EL.L() for x in (.5,.9,.99,.999)]): print(r,flush=True)
