"""Response operator of the core without any reference to the comparison function: (tau at x_i(s)) -> dkappa(x_i,t), m(x_i,t), for the core at rest at t_f-1.5, t_f = time at which the zero of theta is at rho_c. Label k=0 at the zero of theta when it is in the core, otherwise at x_i.
Kernels as functions of t-t_f, s-t_f; distances between consecutive solutions in the norm sup_t int|.|ds. usage: g ref names"""
from kern import *
tf=dict(s2B=3.3323,s3B=5.1803,s4B=7.0329,s5B=8.8658)
def raw(o,t0,t1):
    n,dt,F,X=o.n,o.dt,o.F,o.X; tr=o.t-tf[o.nm]-0.; j0=int(np.searchsorted(tr,t0)); j1=min(n,int(np.searchsorted(tr,t1))); keep=o.xg.copy(); o.xg=np.where(o.xf>0,np.minimum(o.xf,o.xi),0.); g=o.xg
    def ops(j):
        a=np.arange(o.lo[j],o.I[j]+1); x=X[j,a]; f=lambda y:F[y][j,a]; B,th,ka,A,Tt=f('B'),f('th'),f('ka'),f('a'),f('Tth'); C=cmat(0,x); M=(C*(2*th*B)[None,:])/(x*B)[:,None]; d=np.arange(len(a)); Y=-((1+A)*ka)[:,None]*M; Y[d,d]+=1; W=C/x[None,:]; W[:,0]+=.5; Kh=(W*B[None,:])@Y/B[:,None]; Ck=(C/x[None,:]*(1+A)[None,:])@M; y=g[j]
        ref=Ck[-1] if y>=x[-1] else (Ck[0]*(y/x[0])**2 if y<=x[0] else (lambda i:Ck[i-1]+(Ck[i]-Ck[i-1])*(y-x[i-1])/(x[i]-x[i-1]))(np.searchsorted(x,y))); R=(B/x)[:,None]*(-Kh+((1+A)*th)[:,None]*M-Tt[:,None]*(ref[None,:]-Ck)); R[d,d]+=(B/x)*A; return a,x,R,M[-1],Kh[-1]
    m=j1-j0; P=np.zeros((o.K,m)); a,x,R,mi,ki=ops(j0); K1,K2=np.zeros((m+1,m)),np.zeros((m+1,m))
    for q in range(m):
        j=j0+q; a1,x1,R1,mi1,ki1=ops(j+1); Y=P[a]+dt/2*(R@P[a]); rhs=np.zeros((len(a1),m)); ia=np.searchsorted(a,a1[a1<=a[-1]]); nn=len(ia); rhs[:nn]=Y[ia]; S=np.eye(len(a1))-dt/2*R1
        if nn<len(a1): S[-1]=0; S[-1,-1]=1; rhs[-1]=0; rhs[-1,q]=1
        N_=np.linalg.solve(S,rhs); P[:]=0; P[a1]=N_; K1[q+1]=ki1@N_; K2[q+1]=mi1@N_; a,x,R=a1,x1,R1
    o.xg=keep; return tr[j0:j1+1],tr[j0+1:j1+1],K1/dt,K2/dt
if __name__=='__main__':
    g,ref=float(sys.argv[1]),float(sys.argv[2]); Z={}; T=np.linspace(-1.,.95,79); S=np.linspace(-1.45,.95,193); ds=S[1]-S[0]
    from scipy.interpolate import RegularGridInterpolator as RG
    for a in sys.argv[3:]:
        o=G(a,g,ref,START,gam=GAM); t,s,K1,K2=raw(o,-1.5,1.); TT,SS=np.meshgrid(T,S,indexing='ij'); Z[a]=[np.where(SS<=TT,RG((t,s),K,bounds_error=False,fill_value=0.)((TT,SS)),0) for K in (K1,K2)]; w=np.gradient(s); i=[np.argmin(abs(t-v)) for v in (-1,-.75,-.5,-.25,0,.25,.5,.75,.95)]; print(a,'x_i/rho_c at t_f %.2f'%np.interp(0,o.t-tf[a],o.xi/o.rc),'| int|K_kappa|ds at t-t_f=-1,-.75,..:',' '.join('%.3f'%(abs(K1[j])@w) for j in i),'| int|K_m|ds:',' '.join('%.3f'%(abs(K2[j])@w) for j in i),flush=True)
    nm=sys.argv[3:]
    for a,b in zip(nm,nm[1:]): print(a,b,'distance of the kernels, sup_t int|.|ds: kappa %.3f, m %.3f; smeared over 0.1 in s: '%tuple((abs(x-y).sum(1)*ds).max() for x,y in zip(Z[a],Z[b])),' '.join('%.3f'%(abs((x-y).cumsum(1)*ds).max()) for x,y in zip(Z[a],Z[b])))
