"""Core kernels on the quotient by the shift. At every time step the core state is projected: Xi -> Xi-al1 psi^ -al2 V with n(Xi)=0, l(Xi)=0, where l is fixed by the background alone.
functional l: 'N' least squares of N on N[V] on (0,x_l), weight (x_l/x)^2 dlog x (CONE_LONG_PERIOD 5), 'T' the same for tau with weight dx. normalization n: 'm' value of m at x_i, 'P' the l-type product with psi^=psi*-l(psi*)V.
Input: tau at x_i(s) of size scale(s); output: dkappa(x_i), sup of |tau| on the core, label rate k(x_i), each divided by scale(t). scale: |m^*_i| ('m') or sup_core|tau^*| ('P').
Also: 'none': projection on psi* only in the old label (check against kern.py). usage: LAB=6 quotker.py name:ref ..."""
from kern import *
class KQ:
    def __init__(q,o,ell='N',norm='m',shift=True,xl=1.,gfac=None):
        q.o=o; n,dt,F,X=o.n,o.dt,o.F,o.X
        def ops(j):
            a=np.arange(o.lo[j],o.I[j]+1); x=X[j,a]; L=len(a); f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]; d=np.arange(L)
            Y=-((1+A)*ka)[:,None]*M; Y[d,d]+=1; W=C/x[None,:]; W[:,0]+=.5; Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; g=o.xg[j]; ins=g<x[-1]
            ref=Ck[-1] if not ins else (Ck[0]*(g/x[0])**2 if g<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(g-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,g))); k=ref[None,:]-Ck
            R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*k); R[d,d]+=(B/x)*A-o.lam
            ts=f('tau').copy(); tv=f('tV').copy(); w=np.gradient(np.log(x)) if L>1 else np.ones(1); use=x<=xl*x[-1]*(1+1e-9)
            if ell=='N': Nm=2*np.diag(th)-A[:,None]*M; Nv=Nm@tv; lv=(Nv*w/x**2*use)@Nm; lv/=lv@tv
            else: lv=tv*w*x*use; lv/=lv@tv
            if shift: ts-=tv*(lv@ts)
            if norm=='m': nv=M[-1].copy(); sc=nv@ts
            else:
                if ell=='N': nv=((Nm@ts)*w/x**2*use)@Nm
                else: nv=ts*w*x*use
                nv/=nv@ts; sc=abs(ts).max()
            return dict(a=a,x=x,R=R,ts=ts,tv=tv,lv=lv,nv=nv,sc=sc,Kh=Kh[-1],kl=k[-1],mi=M[-1])
        p=ops(0); N0=len(p['a']); ncol=N0+n+1; P=np.zeros((o.K,ncol)); P[p['a'],np.arange(N0)]=abs(p['sc'])
        def proj(p,Y,Z=None):
            V=np.c_[p['ts'],p['tv']] if shift else p['ts'][:,None]; Q=np.vstack([p['nv'],p['lv']]) if shift else p['nv'][None]; Z=0*V if Z is None else Z; al=np.linalg.solve(Q@(V-Z),Q@Y); return Y-(V-Z)@al,al
        P[p['a']],_=proj(p,P[p['a']]); q.Kc=np.zeros((n+1,ncol)); q.Kt=np.zeros((n+1,ncol)); q.Ks=np.zeros((n+1,ncol)); q.sc=np.zeros(n+1); q.cs=np.zeros(n+1); q.dl=np.zeros((n+1,ncol)); q.mh=np.zeros(n+1); q.r=np.zeros(n+1); q.keta=np.zeros((n+1,ncol))
        def rec(j,p,Y): s=q.sc[j]=p['sc']; q.Kc[j]=p['Kh']@Y/s; q.mh[j]=p['mi']@p['ts']; q.r[j]=p['ts'][-1]/s; b=abs(Y)[:,N0:].sum(1); i=b.argmax(); q.Ks[j]=Y[i]/s; q.Kt[j]=p['mi']@Y/s
        rec(0,p,P[p['a']])
        for j in range(n):
            p1=ops(j+1); a,a1=p['a'],p1['a']; old=P[a]; kold=p['kl']@old; Y=old+dt/2*(p['R']@old); rhs=np.zeros((len(a1),ncol)); ia=np.searchsorted(a,a1[a1<=a[-1]]); nn=len(ia); rhs[:nn]=Y[ia]; S=np.eye(len(a1))-dt/2*p1['R']
            if nn<len(a1):
                S[-1]=0; S[-1,-1]=1; rhs[-1]=0; rhs[-1,N0+j+1]=abs(p1['sc']); U=np.zeros((len(a1),2)); U[-1]=p1['ts'][-1],p1['tv'][-1]; Z=np.linalg.solve(S,np.c_[rhs,U]); N_,al=proj(p1,Z[:,:-2],Z[:,-2:] if shift else Z[:,-2:-1])
            else: N_,al=proj(p1,np.linalg.solve(S,rhs))
            P[:]=0; P[a1]=N_; p=p1; rec(j+1,p,N_); q.dl[j+1]=al[-1]/dt/p['sc'] if shift else 0
            q.keta[j+1]=(p['kl']@N_+kold+ (2*al[-1]/dt if shift else 0))/2/p['sc']; 
        q.N0=N0; q.xe=p['x']/p['x'][-1]; q.Pe=P[p['a']]/p['sc']; q.keta[0]=q.keta[1]
def tfront(o): j=np.where((o.xf[:-1]>o.rc[:-1])&(o.xf[1:]<=o.rc[1:]))[0]; return o.t[j[0]] if len(j) else np.nan
if __name__=='__main__':
    for a in sys.argv[1:]:
        nm,ref=a.split(':'); o=G(nm,3.,float(ref),START,gam=GAM); s=o.t-tfront(o); T=np.arange(-1.5,1.1,.25); J=[int(abs(s-v).argmin()) for v in T]; n=o.n; print('%s H %.3f L=log(1/min rho_c) %.3f | columns t-t_f = -1.5(.25)1'%(a,o.H,-np.log(o.rc.min())))
        for lab,kw in (('old label, n=m_i',dict(shift=False)),('l=N, n=m_i',dict(ell='N')),('l=T, n=m_i',dict(ell='T')),('l=N, n=P',dict(ell='N',norm='P')),('l=T, n=P',dict(ell='T',norm='P')),('old label, n=P (T)',dict(ell='T',norm='P',shift=False))):
            q=KQ(o,**kw); f=lambda A:abs(A[:,q.N0:]).sum(1); k,sp,m=f(q.Kc),f(q.Ks),f(q.Kt); late=s>-o.H/2*0-3
            print('  %-20s max|K_kappa| %.3f at %.2f | max sup_core|tau| %.3f at %.2f | |m_i| %.3f | min scale/sup|tau^*| %.3f, sign changes of m^*_i %d'%(lab,k.max(),s[k.argmax()],sp.max(),s[sp.argmax()],m.max(),min(abs(q.sc)/np.array([1 if kw.get('norm')=='P' else np.nanmax(abs(o.F['tau'][j,o.lo[j]:o.I[j]+1])) for j in range(n+1)])),(np.diff(np.sign(q.mh))!=0).sum()))
            print('      K_kappa',' '.join('%7.3f'%k[j] for j in J)); print('      sup|tau|',' '.join('%7.3f'%sp[j] for j in J)); print('      scale  ',' '.join('%7.3f'%abs(q.sc[j]) for j in J),flush=True)
