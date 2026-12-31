"""Convexity of K in sigma=s^2 at arrival, at fixed labels (y,v), and at fixed (u,v). Also D_in = K - log(1-mu0(V)). Grid: 41 uniform sigma in (0,.98 s*^2] and s*^2(1-10^-x), x to 4.
Q = K K''/(K')^2 from divided differences (weak field: 2K4/K2^2; convexity: >=0). Rows: line,N, min Q at arrival (sigma,V,K), min Q for D_in, then negatives at fixed (y,v) and (u,v)."""
import ev_lines as EL,dn,numpy as np,sys,csv,pair
from multiprocessing import get_context
G=EL.G
def lines():
    d={k:(R,f,None) for k,(R,f) in EL.L().items()}
    for i,(a,b,c,e,sg,q) in enumerate(((1,.3,3.,.5,1,.8109),(1,.3,3.,.5,-1,.8516),(1,.3,5.5,.2,-1,.9717),(1,.3,6.,2.,-1,.98106),(.45,.1,1.,.3,1,.9),(.45,.1,1.,.3,-1,.9))):
        for z in (-.02,-1e-3,1e-3,.02): d['dbl%d_%g'%(i,z)]=(e*3+c,(a,b,c,e,sg,q*(1+z)),1)
    for sd in range(6):
        a=np.random.default_rng(sd).normal(size=12);d['rough%d'%sd]=(2.,lambda r,a=a:sum(x*np.abs(r-c)**1.05*(np.sign(r-c) if j%2 else 1) for j,(x,c) in enumerate(zip(a,np.linspace(.1,1.8,12)))),None)
    for p in (.15,.4,.7): d['pow%g'%p]=(1.6,lambda r,p=p:np.abs(1-r*r)**p,None)
    d['log']=(1.6,lambda r:-.5*np.log((1-r*r)**2+1e-6),None);d['packet']=(4.,lambda r:np.cos(9*r)*np.exp(-((r-1.5)/.6)**2),None);return d
def data(k,v):
    R,f,t=lines()[k]
    if t is None: return f(v+1e-300)
    a,b,c,e,sg,q=f;x=G(v,a,b);y=G(v,c,e);return x*EL.thr(v,x)+sg*q*y*EL.thr(v,y)
def grid(k,N):
    R=lines()[k][0];return dn.grid(R,N,1.,.01,.4) if k[:3] in ('pow','log') else np.linspace(0,R,N+1)
def Q(Y,sg):
    d=np.diff(Y,axis=0)/np.diff(sg)[:,None];c=2*np.diff(d,axis=0)/(sg[2:]-sg[:-2])[:,None];return Y[1:-1]*c/((d[1:]+d[:-1])/2)**2,c
def job(a):
    k,N=a;v=grid(k,N);h=data(k,v);s0=EL.thr(v,h,1e-10);sg=np.unique(np.r_[np.linspace(0,.98,42)[1:],1-10**-np.arange(1.75,4.01,.15)]);K=np.array([dn.run(v,h*s0*x**.5)[2] for x in sg]);j=np.arange(N//25,len(v)-1)
    q,_=Q(K[:,j],sg);q=np.where(K[1:-1][:,j]>1e-5,q,9.);i=np.unravel_index(np.argmin(q),q.shape);o=['%.4f'%q[i],'%.4f'%sg[i[0]+1],'%.3f'%v[j[i[1]]],'%.3g'%K[i[0]+1,j[i[1]]]]
    dr=np.diff(v);cum=lambda F:np.r_[0,np.cumsum((F[1:]+F[:-1])/2*dr)];th=h*s0-np.r_[h[0]*s0,cum(h*s0)[1:]/v[1:]];L=cum(np.r_[0,th[1:]**2/v[1:]]);mu=np.array([np.log(cum(np.exp(x*L))[1:]/v[1:])-x*L[1:] for x in sg]);Di=K[:,j]-mu[:,j-1]
    q2,_=Q(Di,sg);q2=np.where(K[1:-1][:,j]>1e-5,q2,9.);o+=['%.4f'%q2.min()]
    if N<=600:
        s2=np.linspace(0,.97,21)[1:];X=[pair.evo(v,h*s0*x**.5)[0] for x in s2];KK=np.array([x[4] for x in X]);U=[np.r_[0,np.cumsum((np.exp(-np.diag(x[4]))[1:]+np.exp(-np.diag(x[4]))[:-1])*dr)] for x in X]
        def cnt(A):
            c=A[2:]-2*A[1:-1]+A[:-2];S=np.abs(A).max(0);c=np.where(S>1e-4,c/np.where(S>0,S,1),9.);c=np.where(np.isfinite(c),c,9.);i=np.unravel_index(np.argmin(c),c.shape);return '%.3g'%c[i],'%.3f'%(c<-1e-6).sum(),str(int((c<8).sum())),tuple(int(z) for z in i)
        T=np.triu(np.ones_like(KK[0]))>0;n=cnt(np.where(T,KK,np.nan));o+=[*n]
        ug=np.linspace(0,U[0][-1],61)[1:];jj=np.arange(N//25,N+1,max(1,N//60));W=np.full((len(s2),len(ug),len(jj)),np.nan)
        for t in range(len(s2)):
            for b,z in enumerate(jj): m=ug<=U[t][z];W[t,m,b]=np.interp(ug[m],U[t][:z+1],KK[t][:z+1,z])
        n=cnt(W);o+=[*n]
    return [k,N]+o
if __name__=='__main__':
    with get_context('fork').Pool(4) as P,open('sigma.csv','w',newline='') as fh:
        w=csv.writer(fh)
        for r in P.imap(job,[(k,N) for N in (300,600,1500,3000) for k in lines()]): w.writerow(r);fh.flush();print(*r,flush=True)
