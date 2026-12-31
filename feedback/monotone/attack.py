"""attack on R3>=1/2 itself after the core has passed: minimize R3 (Q=0) or 6 c1^2 c4/c2^3 /6=R4 (Q=1), c2/c1^2 (Q=2), c3/c1^3 (Q=3) over labels y>=10*(smallest core scale), core scales down to 1e-5"""
import sys;sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2],sys.argv[3]]
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from drop import data,series,np,minimize,time
def dat(p,N): q=np.array(p);return data2(q,N)
from reftest import th
def data2(p,N):
    c=[10**-min(abs(p[0]),5),.3*10**-min(abs(p[1]),4),min(.95,10**-min(abs(p[2]),1))];eps=min(c)/3
    v=np.linspace(0,1,N);L=np.arcsinh(1/eps);v=eps*np.sinh(L*v);v[0]=0;v[-1]=1;vp=np.hypot(v,eps)*L/(N-1);h=0
    for a,q,w in zip(p[3:6],c,p[6:9]): h=h+a*th(v,1.,1.,q,q*np.clip(abs(w),.25,1.))[3]
    return v,vp,h,min(c)
def m(p,N,Q):
    v,vp,h,cm=data2(p,N);c1,c2,c3,c4=series(v,vp,h/np.max(abs(h)));j=np.arange(N)[None];i=np.arange(0,N,2)[:,None]
    with np.errstate(all='ignore'): q=[c1*c3/c2**2,c1**2*c4/c2**3,c2/c1**2,c3/c1**3][Q]
    ok=(j>=i+N//16)&(v[i]>=10*cm)&np.isfinite(q);z=np.where(ok,q,9e9);k=np.unravel_index(z.argmin(),z.shape);return z[k],v[2*k[0]],v[k[1]],np.where(ok,c3/c1**3,9e9).min(),np.where(ok,c2/c1**2,9e9).min()
if __name__=='__main__':
    Q=int(sys.argv[3]);rng=np.random.default_rng(int(sys.argv[1]));t0=time.time();res=[]
    def safe(p):
        try: return float(m(p,241,Q)[0])
        except Exception: return 9e9
    while time.time()-t0<float(sys.argv[2]):
        p=np.concatenate([rng.uniform(1,5,1),rng.uniform(0,4,1),rng.uniform(0,1,1),rng.normal(size=3)*[3,2,1],rng.uniform(.3,1,3)]);r=minimize(safe,p,method='Nelder-Mead',options=dict(maxfev=500));res.append((r.fun,r.x))
    print('Q',['R3','R4','W4/W2^2','c3/c1^3'][Q],'searches',len(res))
    for f,p in sorted(res,key=lambda q:q[0])[:3]:
        print('%.4f'%f,np.round(p,4).tolist(),*['\n   N=%d value %.4g y=%.4g v=%.4g, min c3/c1^3 %.3g, min c2/c1^2 %.3g'%(N,*m(p,N,Q)) for N in (481,961,1921)],flush=True)
