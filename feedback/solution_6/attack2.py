"""Exact linear flow on (0,1] for the cone of two.py (representative l(psi)=0, weight x^d): sup over all grid data of the cone (one-ray perturbations and jumps included), linearized (w0->0); worst one-ray and one-jump data; exact ratios at finite w0. usage: LAB=6 TH=0 SM=1 attack2.py name:ref d w0"""
from two import *; from phases import full; from scipy.optimize import linprog
def l1c(z,C):
    """min_mu sum|z-mu C| (C: 2 x n), dual of the sup over |delta|<=1 with C delta=0"""
    n=len(z); s=abs(z).max(); r=linprog(-z/s,A_eq=C/abs(C).max(1)[:,None],b_eq=np.zeros(len(C)),bounds=(-1,1),method='highs'); return -r.fun*s,r.x
a,d,w0=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); h=H2(o,1.); n=o.n; F=o.F; om=lambda x:np.asarray(x)**d; beta=.5
def rowl(j):
    k=np.arange(o.lo[j],o.I[j]+1); x=o.X[j,k]; f=lambda y:F[y][j,k]; C=cmat(0,x); M=(C*(2*f('th')*f('B'))[None,:])/(x*f('B'))[:,None]; w=np.gradient(np.log(x)); Nm=2*np.diag(f('th'))-f('a')[:,None]*M; Nv=Nm@f('tV'); lv=(Nv*w/x**2)@Nm; return lv/(lv@f('tV')),M[-1]
# data: hat representative at t0
a0=np.arange(o.lo[0],o.K); x=o.X[0,a0]; I=o.I[0]-o.lo[0]; m=h.F['m'][0,a0]; rho=h.rho[0,a0]; N=len(a0); l=np.log(x); J=np.zeros((N,N)); J[np.arange(I),np.arange(I)]=beta*m[I]*om(o.xi[0]); dl=np.diff(l[I:]); no=N-I; C=np.tril(np.ones((no,no)),-1)*(np.r_[dl,0]/2+np.r_[0,dl]/2)[None,:]; C[np.arange(no),np.arange(no)]=np.r_[0,dl]/2; C[:,0]=np.r_[0,np.full(no-1,dl[0]/2)]; thw=2*F['th'][0,a0[I:]]
J[I:,I:]=np.diag(m[I:]*om(x[I:]))+(m*rho)[I:,None]*(C*(thw*om(x[I:]))[None,:]); lv,mv=rowl(0); con=np.vstack([mv@J[:I+1],lv@J[:I+1]])
ts=h.F['tau'][0,a0]
def end(P):
    a1,x1,E,M,_=full(o,P,0,n); lv,_=rowl(n); q=o.I[n]-o.lo[n]+1; E=E-np.outer(F['tV'][n,a1],lv@E[:q]); return a1,x1,E,M@E
a1,x1,E,ME=end(np.c_[J,ts]); td,md=E[:,-1],ME[:,-1]; E,ME=E[:,:-1],ME[:,:-1]; i1=o.I[n]-a1[0]; rs=td/md; best=(0,);one=0;jmp=0
for k in range(i1,len(a1),3):
    z=(E[k]-rs[k]*ME[k])/md[k]/om(x1[k]); v,dd_=l1c(z,con); best=max(best,(v,k,tuple(dd_))); one=max(one,abs(z[I+1:]).max()); jmp=max(jmp,abs(np.cumsum(z[I+1:][::-1])).max())
co=0; coj=0
for k in range(0,i1,3):
    z=(E[k]-td[k]/md[i1]*ME[i1])/md[i1]/beta/om(o.xi[n]); co=max(co,l1c(z,con)[0]); coj=max(coj,abs(np.cumsum(z[I+1:][::-1])).max())
dw=np.array(best[2]); T=[]                                    # exact ratio at finite w0 for the worst data
for sg in (1,-1):
    de=sg*dw; mm=m[I:]*np.exp(C@(thw*w0*om(x[I:])*de[I:])); t=ts.copy(); t[I:]=(rho[I:]+w0*om(x[I:])*de[I:])*mm; t[:I]+=w0*J[:I,:I]@de[:I]; T.append(t)
_,_,P,MP=end(np.array(T).T); fin=(abs(P[i1:]/MP[i1:]-rs[i1:,None])/om(x1[i1:])[:,None]).max()/w0
print('%s d %.2f: exact flow, w0->0: outer %.4f (x=%.3f), core %.4f; one ray %.4f, one jump outer %.4f core %.4f | exact ratio of the worst data at w0=%g: %.4f, m>0 at the end: %s'%(a,d,best[0],x1[best[1]],co,one,jmp,coj,w0,fin,(MP[i1:]>0).all()),flush=True)
