"""Attacks. b: concavity in s of the outer threshold b*(s) from ../scan/dbl_*.csv (needed if the dispersing set is convex).
k: convexity in s of K(V;s) near threshold (slopes of K between neighboring s must increase). l: level-set test near threshold and local search minimizing it. c: local search for nonconvexity of the dispersing set."""
import ev_lines as EL,dn,numpy as np,sys,csv,glob
from multiprocessing import get_context
def b():
    for f in sorted(glob.glob('../scan/dbl_*.csv')):
        A=np.array([[float(x) for x in l[:5]] for l in csv.reader(open(f))]);A=A[np.argsort(A[:,0])];s=A[:,1];B=(A[:,2]+A[:,3])/2;x=A[:,0]
        d=np.diff(B)/np.diff(s) if abs(B[0]/s[0]-A[0,4])<1e-6 else None
        if d is None: print(f,'columns?');continue
        err=(A[:,3]-A[:,2]).max()/np.diff(s);dd=np.diff(d);bad=dd>2*(err[1:]+err[:-1]);print(f[7:],'n',len(s),'x max',x.max(),'db/ds first,last %.4g %.4g'%(d[0],d[-1]),'steps up beyond bisection error:',[(round(x[i+1],2),'%.3g'%(dd[i]/abs(d[i]))) for i in np.where(bad)[0]][:12])
def kk(a):
    k,N=a;R,f=EL.L()[k];v0=np.linspace(0,R,1201);h0=f(v0+1e-300);s0=EL.thr(v0,h0,1e-6);c=v0[dn.run(v0,h0*s0*1.0001)[1]-1];
    v=dn.grid(R,N,c,1e-3,.6);h=f(v+1e-300);s0=EL.thr(v,h,1e-11);n=dn.run(v,h*s0*(1+1e-9))[1];x=np.arange(.02,5.01,.1);s=1-10**-x;K=np.array([dn.run(v,h*s0*q)[2] for q in s]);D=np.diff(K,axis=0)/np.diff(s)[:,None];r=np.diff(D,axis=0)/(np.abs(D[1:])+np.abs(D[:-1])+1e-30)
    J=np.where((v>R/20))[0];m=K[1:-1][:,J]>1e-3;Z=np.where(m,r[:,J],9);i=np.unravel_index(np.argmin(Z),Z.shape);jl=len(v)-1
    return '%s N %d v*~%.4f min rel slope step %.4f at x=%.2f V=%.4f K=%.3f | last ray min %.4f at x=%.2f | number of negative %d of %d'%(k,N,c,Z[i],x[i[0]+1],v[J[i[1]]],K[i[0]+1,J[i[1]]],Z[:,-1].min(),x[1+np.argmin(Z[:,-1])],(Z<0).sum(),m.sum())
def level(v,h,x,nl=15,floor=1e-3,ret=0):
    """min over levels and rays of dK[F]/dK2[F] (K2 = weak-field form at the same h, F = smooth step at a level of h); only where dK2[F] >= 1e-3 K2 and K>floor"""
    a=dn.run(v,h);N=len(v)
    if a[0]: return 9.
    p=np.ptp(h);e=1e-3*max(1-x,1e-4)*p;O=[];W=[];t=1e-3/p;lv=np.unique(np.quantile(h,np.linspace(.04,.96,nl)));k2=dn.run(v,t*h)[2]/t**2
    for q in lv:
        F=1/(1+np.exp(np.clip(-(h-q)/(.02*p),-500,500)));P,M=dn.run(v,h+e*F),dn.run(v,h-e*F)
        if P[0] or M[0]: return 9.
        O.append((P[2]-M[2])/(2*e));W.append((dn.run(v,t*(h+.1*p*F))[2]-dn.run(v,t*(h-.1*p*F))[2])/(.2*p*t*t))
    O=np.array(O)[:,N//20:];W=np.array(W)[:,N//20:];k=a[2][N//20:];ok=(k>floor)&(W*p>1e-3*k2[N//20:])
    with np.errstate(all='ignore'): Z=np.where(ok,O/W,9.)
    i=np.unravel_index(np.argmin(Z),Z.shape)
    return (float(Z[i]),float(v[N//20+i[1]]),float(k[i[1]]),float(np.mean(h>lv[i[0]]))) if ret else float(Z[i])
B=lambda v:np.array([np.cos(np.pi*k*v/2.)/(1+k)**.5 for k in range(1,15)])
def lsearch(a):
    sd,x=a;g=np.random.default_rng(sd);v=np.linspace(0,2.,301);b=B(v);f=lambda c:level(v,(c@b)*EL.thr(v,c@b,1e-5)*x,x,11,1e-3)
    c=g.normal(size=14)*np.exp(-np.arange(14)/g.uniform(2,15));y=f(c);sg=.3
    for _ in range(500):
        d=c+sg*np.abs(c).max()*g.normal(size=14)*(g.random(14)<.4);z=f(d)
        if z<y: y,c=z,d;sg*=1.2
        else: sg=max(sg*.96,.005)
    o=[]
    for N in (601,1201,2401): w=np.linspace(0,2.,N);h=c@B(w);o.append(level(w,h*EL.thr(w,h)*x,x,15,1e-3,1))
    np.save('lbest_%d_%g.npy'%a,c);return 'level search seed %d s/s* %g: 300 rays %.4f | 600,1200,2400: '%(sd,x,y)+' '.join('(%.4f V %.2f K %.3g frac %.2f)'%q for q in o)
def norm2(v,h): return dn.run(v,1e-3*h/np.abs(h).max())[2][-1]*1e6*np.abs(h).max()**2
def conv(v,c1,c2,tol):
    b=B(v);h1=c1@b;h2=c2@b;h1=h1*EL.thr(v,h1,tol);h2=h2*EL.thr(v,h2,tol);return (EL.thr(v,(h1+h2)/2,tol)-1)/(max(norm2(v,(h1-h2)/2),1e-12))
def csearch(sd):
    g=np.random.default_rng(100+sd);v=np.linspace(0,2.,251);f=lambda c:conv(v,c[0],c[1],1e-7)
    c=g.normal(size=(2,14))*np.exp(-np.arange(14)/g.uniform(2,15));y=f(c);sg=.3
    for _ in range(500):
        d=c+sg*np.abs(c).max()*g.normal(size=(2,14))*(g.random((2,14))<.3);z=f(d)
        if z<y: y,c=z,d;sg*=1.2
        else: sg=max(sg*.96,.005)
    np.save('cbest_%d.npy'%sd,c);return 'convexity search seed %d: 250 rays %.5f | 500,1000,2000: '%(sd,y)+' '.join('%.5f'%conv(np.linspace(0,2.,N),c[0],c[1],1e-9) for N in (501,1001,2001))
def lnear(a):
    k,x,N=a;R,f=EL.L()[k];v0=np.linspace(0,R,801);h0=f(v0+1e-300);c=v0[dn.run(v0,h0*EL.thr(v0,h0)*1.001)[1]-1];v=dn.grid(R,N,c,1e-2,.6);h=f(v+1e-300);return 'near %s s/s* %g N %d: %s'%(k,x,N,level(v,h*EL.thr(v,h,1e-10)*x,x,15,1e-3,1))
if __name__=='__main__':
    m=sys.argv[1]
    if m=='b': b()
    else:
        F,Q=dict(k=(kk,[(k,N) for k in EL.L() for N in (800,1600)]),n=(lnear,[(k,x,N) for k in EL.L() for x in (.99,.999,.9999) for N in (800,1600)]),l=(lsearch,[(s,x) for s in range(4) for x in (.3,.9)]),c=(csearch,range(8)))[m]
        with get_context('fork').Pool(4) as P:
            for r in P.imap(F,Q): print(r,flush=True)
