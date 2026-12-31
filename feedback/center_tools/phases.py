"""Which part of the half period contracts? Exact linear flow (functions copied from attack.py), tube |drho|<=w0 (x>=x_i), |dtau|<=.5 w0 m_i (core) at time t1, ratio sup|drho|/w0 and core ratio at t2 (w0->0), for consecutive intervals and for the whole half period. Label rule of CENTER_TOOLS (TH=0 SM=1 LAB=6). usage: phases.py name:ref"""
from quotker import *; from attack import wmed
def full(o,P,j0,j1):
    n,dt,F,X=o.n,o.dt,o.F,o.X
    def ops(j):
        a=np.arange(o.lo[j],o.K); x=X[j,a]; f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]; d=np.arange(len(a)); Y=-((1+A)*ka)[:,None]*M; Y[d,d]+=1; W=C/x[None,:]; W[:,0]+=.5; Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; g=o.xg[j]
        ref=Ck[-1] if g>=1 else (Ck[0]*(g/x[0])**2 if g<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(g-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,g))); k=ref[None,:]-Ck; R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*k); R[d,d]+=(B/x)*A-o.lam; return a,x,R,M
    a,x,R,M=ops(j0); M0=M
    for j in range(j0,j1): a1,x1,R1,M1=ops(j+1); s=a1[0]-a[0]; P=np.linalg.solve(np.eye(len(a1))-dt/2*R1,(P+dt/2*(R@P))[s:]); a,x,R,M=a1,x1,R1,M1
    return a,x,P,M,M0
def tube(o,j,beta=.5):
    F=o.F; a=np.arange(o.lo[j],o.K); x=o.X[j,a]; I=o.I[j]-o.lo[j]; m=F['m'][j,a]; N=len(a); l=np.log(x); J=np.zeros((N,N)); J[np.arange(I),np.arange(I)]=beta*m[I]; d=np.diff(l[I:]); no=N-I; C=np.tril(np.ones((no,no)),-1)*(np.r_[d,0]/2+np.r_[0,d]/2)[None,:]; C[np.arange(no),np.arange(no)]=np.r_[0,d]/2; C[:,0]=np.r_[0,np.full(no-1,d[0]/2)]; J[I:,I:]=np.diag(m[I:])+(m*o.rho[j,a])[I:,None]*(C*(2*F['th'][j,a[I:]])[None,:]); return J,I
def ratio(o,j0,j1,beta=.5):
    J,I=tube(o,j0,beta); a=np.arange(o.lo[j0],o.K); a1,x1,E,M,M0=full(o,np.c_[J,o.F['tau'][j0,a]],j0,j1); td=E[:,-1]; E=E[:,:-1]; md=M@td; con=M0[I]@J; con[I+1:]=0; i1=o.I[j1]-a1[0]; rs=td/md; ME=M@E; q=lambda r:abs(r-wmed(r[:I],con[:I])*con).sum(); out=max(q((E[k]-rs[k]*ME[k])/md[k]) for k in range(i1,len(a1),2)); co=max(q((E[k]-td[k]/md[i1]*ME[i1])/md[i1])/beta for k in range(0,i1,2)); return out,co
if __name__=='__main__':
    for a in sys.argv[1:]:
        nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); n=o.n; tf=tfront(o); s=o.t-tf; th=o.F['th'][:,-1]; je=int(np.where(np.abs(th)<.9)[0][0]); jx=int(np.where(o.xf>0)[0][0]); js=int(np.where((o.xf>0)&(o.xf<=o.xi))[0][0]); jp=int(abs(s-.5).argmin()); P=[0,je,js,jp,n]
        r=[ratio(o,p,q) for p,q in zip(P,P[1:])]; w=ratio(o,0,n); print('%s | outer, core ratio: plateau [t0,|theta_C|=0.9] (length %.2f) %.3f %.3f | front between C and core (%.2f) %.3f %.3f | front in the core (%.2f) %.3f %.3f | rest (%.2f) %.3f %.3f | whole half period %.4f %.4f'%(a,*sum([(o.t[q]-o.t[p],*v) for p,q,v in zip(P,P[1:],r)],()),*w),flush=True)
