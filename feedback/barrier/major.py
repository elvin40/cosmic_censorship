"""(1) Test-field: growth rate of the positive majorant (kernel replaced by its absolute value) = best bound obtainable from any weight omega(t,xi) in L1. (2) same for full generator. (3) area growth in weighted L2: norm^2=int x^al e^{be2 xi} W^2 dxi:
mean over t of the two largest eigenvalues of the symmetric part, and log(s1 s2)/(2H) of the half period map."""
from cases import *; from multiprocessing import Pool
from scipy.optimize import minimize
def qw(b): q=np.full(b.G.N,b.d); q[0]=q[-1]=b.d/2; return q
def majorant(b,full,be):
    n=int(np.ceil(b.H/(.8*b.d))); dt=b.H/n; P=np.eye(b.G.N); f=np.exp(-be*b.G.xi)
    def g(t):
        c=b.co(t); dpx=np.abs(b.D@c['px']); A,B,M,_=b.L(t,be,parts=True); K=(dpx)[:,None]*b.C*b.x*f/f[:,None]
        return A+K+(np.abs(M) if full else 0)
    l0=g(b.t0)
    for k in range(n):
        lm,l1=g(b.t0+(k+.5)*dt),g(b.t0+(k+1)*dt); k1=l0@P; k2=lm@(P+dt/2*k1); k3=lm@(P+dt/2*k2); k4=l1@(P+dt*k3); P=P+dt/6*(k1+2*k2+2*k3+k4); l0=l1
    return np.log(abs(np.linalg.eigvals(P)).max())/b.H
def area(b,par,ts=12,Ls=None,Pm=None):
    al,be=par; v=np.sqrt(np.maximum(b.x,1e-9)**al*np.exp(be*b.G.xi)*qw(b)); k=slice(1,None); S=[]
    for L in Ls: A=(v[:,None]*L/v)[k,k]; S.append(np.linalg.eigvalsh((A+A.T)/2)[-2:])
    s=np.linalg.svd((v[:,None]*Pm/v)[k,k],compute_uv=False)[:3]; S=np.array(S); return S.sum(1).mean()/2,S[:,1].mean(),np.log(s[0]*s[1])/2/b.H,np.log(s)/b.H
def job(nm):
    b=make(nm,10.,.05); a,c0,_=Lam(b); be=.8*min(a/(1-a),1); Ls=[b.L(b.t0+(k+.5)*b.H/12) for k in range(12)]; P0m,Pm=b.map(0.,(0.,1.)); l=rates(Pm,b.H,1)[0][0].real
    m0,m1=majorant(b,False,0.),majorant(b,True,0.); best=None
    for al0 in (1.,3.):
        r=minimize(lambda p:area(b,p,Ls=Ls,Pm=Pm)[0]+1e3*max(0,-p[0])+1e3*max(0,p[1]-1.9*a/(1-a)),(al0,be),method='Nelder-Mead',options=dict(maxiter=40,xatol=.02,fatol=.002))
        if best is None or r.fun<best.fun: best=r
    r2=minimize(lambda p:area(b,p,Ls=Ls[:1],Pm=Pm)[2]+1e3*max(0,-p[0])+1e3*max(0,p[1]-1.9*a/(1-a)),best.x,method='Nelder-Mead',options=dict(maxiter=40,xatol=.02,fatol=.002))
    A=area(b,best.x,Ls=Ls,Pm=Pm); B=area(b,r2.x,Ls=Ls,Pm=Pm)
    return '%-14s <a>=%.4f top=%.3f | test field: c0 %.3f majorant %.3f (/<a> %.3f) | full majorant %.3f | instant area rate/2 %.3f (top eig %.3f) at al,be=%s | window area rate/2 %.3f sing rates %s at %s | 1-<a> %.3f'%(nm,a,l,c0,m0,m0/a,m1,A[0],A[1],np.round(best.x,2),B[2],np.round(B[3],2),np.round(r2.x,2),1-a)
if __name__=='__main__':
    with Pool(6) as p:
        for r in p.imap(job,['path %g'%s for s in (.2,.4,.6,.7,.8,.9,1.)]+['rough 8','rough 11','rough 16','rough 20','rough 22','rough 35','long 3 1.8 0','long 4 1.8 0']+CSS[1:],1): print(r,flush=True)
