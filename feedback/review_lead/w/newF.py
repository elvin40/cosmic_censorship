"""Extended-domain Newton from guess2 coefficients. args gfile XL KMAX grids"""
import ext as X, numpy as np, sys; from scipy.interpolate import CubicSpline; from multiprocessing import get_context
z=dict(np.load(sys.argv[1])); S=CubicSpline(z['t'],z['C']); XM=float(z['XM'])
def G(p,t0,H,kmax,window=.12):
    n=600; s=np.arange(n)/n; Y=S(t0+s*H); D=S(t0)+S(t0+H); Y=Y.copy()
    # blend: overlap average of h(t) and -h(t+H) near the ends of the half period; constant (field shift) removed
    c0=np.zeros(Y.shape[1]); c0[0]=D[0]/2; 
    A=S(t0+s*H)-c0; B=-(S(t0+(s+1)*H)-c0) if t0+2*H<z['t'][-1] else None
    A=A-(D-2*c0)[None]*(.5-s[:,None]*0) ; F=np.r_[A,-A]; c=np.fft.fft(F,axis=0)/(2*n); k=np.fft.fftfreq(2*n,1/(2*n)); W=np.exp(-(abs(k)/kmax)**8); c=c*W[:,None]; c[abs(k)%2==0]=0; c[abs(k)>2*p.nt-1]=0
    Z=np.real(np.exp(2j*np.pi*np.outer(np.arange(p.nt)/(2*p.nt),k))@c); return np.r_[(Z@np.cos(np.outer(np.arccos(np.clip(2*p.o.x/XM-1,-1,1)),np.arange(Z.shape[1]))).T).ravel(),.5/H]
def J(a):
    t0,H,XL,K,g=a; out=[]; u=None
    for k,gg in enumerate(g):
        q=X.PE(*gg,XL); w=G(q,z['t'][0]+t0,H,K) if u is None else X.resample(p,u,q)
        if u is None: out.append('guess %s rms res %.2e'%(X.fm(X.info(q,w)),np.sqrt(np.mean(q.F(w)**2))))
        v,tr,ok=q.newton(w,it=40); out.append('%s %s steps %s res %.1e %s'%(gg,ok,['%.1e'%x[0] for x in tr[:3]+tr[-1:]],tr[-1][1],X.fm(X.info(q,v)))); p,u=q,v
        if not ok and not (tr[-1][0]<1e-3): break
    return (t0,H),ok,out,u,gg
if __name__=='__main__':
    XL=float(sys.argv[2]); K=float(sys.argv[3]); g=[tuple(map(int,s.split(':'))) for s in sys.argv[4:]]
    with get_context('fork').Pool(4) as P:
        for a,ok,o,u,gg in P.imap(J,[(t0,H,XL,K,g) for t0 in (.1,.8,1.5,2.2) for H in (3.85,)]):
            print(a,ok,*o,sep='\n   ',flush=True)
            if ok: np.savez('extF_%.2f_%.1f.npz'%(XL,a[0]),u=u,nt=gg[0],nx=gg[1],XL=XL)
