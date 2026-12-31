"""Q3: is the explicit cone K={J tau>=0, m*J tau<=tau<=M*J tau}, J=average over (0,x), tau=delta theta, mapped into sg*K by the half-period map S(t0)?
K is invariant under the plateau flow e^t e^{3tJ} for every 0<=m<M (J is positive and commutes with the flow).
By linear programs over K, normalized by int tau dx=1: worst value of (1-mJ)(sg*S tau)(x_i)/x_i and of (M J-1)(sg*S tau)(x_i)/x_i at every node; and g=min int sg*S tau dx, which gives rate>=log(g)/H if K is invariant.
usage: NAME M NE K EPS m1:M1,m2:M2,... nphase or comma list of phases, [number of half periods, default 1]"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *
from scipy.optimize import linprog
nm=sys.argv[1]; m,ne,k=map(int,sys.argv[2:5]); s=BG(nm,m,ne,k,float(sys.argv[5])); Ms=[tuple(float(z) for z in q.split(':')) for q in sys.argv[6].split(',')]; nph=sys.argv[7]; KP=int(sys.argv[8]) if len(sys.argv)>8 else 1; n=s.m; x=s.x; nx=s.nx; H=s.H; T=s.Th
E,M=s.maps(1.); w=np.linalg.eigvals(M); w=w[np.argsort(-abs(w))]; sg=np.sign(w[0].real); SC=abs(w[0]); ix=np.argsort(x); ix=ix[x[ix]>0]; X=x[ix]; J=s.o.A
print(nm,sys.argv[2:],'H %.4f 1-kappa %.4f'%(H,1-s.kap),'rates',fmt(w[:3],H),'sg',sg,flush=True)
po=np.linalg.pinv(np.vstack([T,s.mean[None]]))[:,:nx]                              # tau (nodes, tau(0)=0) -> psi, mean 0
Dg=x.copy(); Dg[Dg==0]=0; Pin=po@np.diag(Dg)[:,ix]                                # variables u=tau/x at the nodes x>0
tb=(T@Pin)[ix]/X[:,None]; print('  representation error %.1e'%abs(tb-np.eye(len(ix))).max()); w1=(s.w@s.V)
for i in ([int(float(q)*n) for q in nph.split(',')] if ('.' in nph) else np.linspace(0,n,int(nph)+1).astype(int)[:-1]):
    Q=np.eye(nx)
    for j in range(n): Q=E[(i+j)%n]@Q
    Q1=sg*Q/SC; wq,vq=np.linalg.eig(Q1); r_=T@vq[:,abs(wq).argmax()].real; r_=r_*np.sign(s.mean@r_); rr=(r_/np.where(x>0,J@r_,1))[ix]; Q=np.linalg.matrix_power(Q1,KP); Y=T@Q@Pin; O1=Y[ix]/X[:,None]; JY=(J@Y)[ix]/X[:,None]; JI=(J@T@Pin)[ix]/X[:,None]; c0=w1@T@Pin; g0=w1@Y; res=[]
    for mm,Mm in Ms:
        A=-np.vstack([Mm*JI-np.eye(len(ix)),np.eye(len(ix))-mm*JI])
        def lp_(c,meth='highs'): return linprog(c,A_ub=A,b_ub=np.zeros(2*len(ix)),A_eq=c0[None],b_eq=[1],bounds=(0,None),method=meth)
        def lp(c):
            z=abs(c).max(); r=lp_(c/z)
            if r.status!=0: r=lp_(c/z,'highs-ipm')
            if r.status!=0: r=lp_(c/z,'highs-ds')
            return r.fun*z if r.status==0 else np.nan
        g=lp(g0); v1=np.array([lp(o) for o in O1-mm*JY]); v2=np.array([lp(o) for o in Mm*JY-O1]); b1=X[v1<0]; b2=X[v2<0]
        nanc=int(np.isnan(v1).sum()+np.isnan(v2).sum()); vm=min(np.nanmin(v1),np.nanmin(v2))
        res.append('m %g M %g: %s min gain/|z1| %.3g -> rate>=%.3f; tau<mJtau possible at %d nodes%s; tau>MJtau at %d nodes%s'%(mm,Mm,('INVARIANT' if len(b1)+len(b2)==0 and nanc==0 else 'no       ')+' [unsolved %d, worst margin %.2g]'%(nanc,vm),g,np.log(max(g,1e-9)*SC**KP)/(KP*H),len(b1),' (x %.3g..%.3g)'%(b1.min(),b1.max()) if len(b1) else '',len(b2),' (x %.3g..%.3g)'%(b2.min(),b2.max()) if len(b2) else ''))
    print(' half periods %d; eigenvector tau_R/(J tau_R) in [%.3f, %.3f], J tau_R>0: %s'%(KP,rr.min(),rr.max(),bool((J@r_)[ix].min()>0)))
    print(' phase %.3f a_C %.2f theta_C %+.2f\n    '%(i/n,s.a[i],s.th[i][-1])+'\n    '.join(res),flush=True)
print(rss())
