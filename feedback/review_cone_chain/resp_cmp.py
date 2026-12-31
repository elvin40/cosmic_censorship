"""True sup over the cone of |dchi_i(t)|/w0 (own flow, linearized, all grid data) against w_chi(t,x_i)/w0 of the chain's majorant (kern.widths, w0->0). The majorant must not be smaller."""
import sys; from flow import *; nm=sys.argv[1]; n=int(sys.argv[2]); b=Bg(nm,n); c=Cone(b,700); X=c.X; i=c.i; M=len(X); no=M-i; l=np.log(X[i:]); d=np.diff(l); f=2*c.th[i:]; mo=c.m[i:]; ro=c.rho(X[i:]); t=np.zeros((M,M)); t[np.arange(i),np.arange(i)]=BETA*c.mi
for k in range(no): e=np.zeros(no); e[k]=1; dm=mo*np.r_[0,np.cumsum(d*((f*e)[1:]+(f*e)[:-1])/2)]; t[i:,i+k]=mo*e+ro*dm
ker=np.zeros(M); ker[:i]=cum_row(X[:i+1],2*(c.th*c.B)[:i+1])[:i]
def nrm(z): s=ker!=0; y=z[s]/ker[s]; w=abs(ker[s]); u=np.argsort(y); mu=y[u][np.searchsorted(np.cumsum(w[u]),w.sum()/2)]; return abs(z-mu*ker).sum()
T=[]; W=[]
def cb(j,x,Q):
    if j and j%(n//40)==0:
        r,Xg,Pg=grid(x,Q); F=fields(b.at(2*j),Xg,Pg); I=lambda f:np.array([np.interp(c.xi[j],Xg,f[:,k]) for k in range(M+1)]); m,kh=I(F[5]),I(F[6]); T.append(j/n); W.append(nrm((kh[:-1]-kh[-1]*m[:-1]/m[-1])/m[-1]))
evolve(b,X,np.c_[psi_of(X,t),c.ps],cb)
import os; os.environ['LAB']='6'; R=D+'/../core_response'; sys.path[:0]=[R]; import base; base.D=base.state.D=D; os.makedirs(D+'/data',exist_ok=True); import kern
o=kern.G(nm,3.,1,0,gam=6.); q=kern.KR(o); r=kern.widths(o,q,1e-6,beta=.5); wi=np.interp(T,np.arange(o.n+1)/o.n,r['wi']); W=np.array(W); print(nm,'sup of true/majorant over t: %.3f'%(W/wi).max(),'\n t/H   ',' '.join('%6.2f'%v for v in T[::4]),'\n true  ',' '.join('%6.3f'%v for v in W[::4]),'\n major.',' '.join('%6.3f'%v for v in wi[::4]),flush=True)
