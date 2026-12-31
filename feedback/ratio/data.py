"""Data lines: name -> (R, f, critical-exponent for clustering). From pairing/ev_lines, pairing/sigma, review_scan/m3, convex_proof_2/near2, review_scan/best."""
import glob
from core import *
import ev_lines as EL,sigma as SG
from scipy.interpolate import CubicSpline
G=EL.G
L={'lead0':(3.,lambda v:v*np.exp(-((v-1.2)/.35)**2)),'lead1':(3.,lambda v:np.exp(-((v-1.0)/.3)**2)-.7*np.exp(-((v-2.0)/.25)**2)),'lead2':(3.,lambda v:np.sin(6*v)*np.exp(-((v-1.5)/.6)**2))}
L.update({k:f[:2] for k,f in EL.L().items()})
for k,f in SG.lines().items():
    if k not in L: L[k]=(f[0],(lambda v,f=f:(lambda x,y:x*thr(np.asarray(v),x)+f[1][4]*f[1][5]*y*thr(np.asarray(v),y))(G(v,*f[1][:2]),G(v,*f[1][2:4]))) if f[2] else f[1])
for i,(q,sg) in enumerate(((6,1),(12,1),(20,1))): L['osc%d'%q]=(3.,lambda v,q=q:np.cos(q*v)*np.exp(-((v-1.3)/.6)**2))
for y,w in ((.05,.02),(.1,.04),(.2,.07)):
    for sg in (1,-1):
        for a in (.1,.4,1.5): L['ker_%g_%d_%g'%(y,sg,a)]=(3.,lambda r,y=y,w=w,sg=sg,a=a:a*G(r,y,w)/G(np.linspace(0,1,2001)[1:],y,w).max()+sg*(1-2*r)*np.exp(-(r/2.2)**8))
for c in (5.,9.):
    for w in (.1,.4):
        for a in (.02,.1,-.05): L['far_%g_%g_%g'%(c,w,a)]=(c+3*w,lambda r,c=c,w=w,a=a:.25*G(r,1.,.3)+a*G(r,c,w)/c)
for c in (12.,): L['farther']=(c+1,lambda r,c=c:.25*G(r,1.,.3)+.3*G(r,c,.3)/c)
def fam(i,j,n=8.):
    x,y=np.array([i,j])/n*np.sqrt(2);r2=x*x+y*y;w=np.array([1-r2/2,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]);w/=np.linalg.norm(w)
    def f(r):
        e=np.exp(-r*r/2);F=[e,(r*r-1.5)*e*.8,(r**4/2-2.5*r*r+15/8)*e*.6];E=[-r*e,.8*e*(2*r-r*(r*r-1.5)),.6*e*(2*r**3-5*r-r*(r**4/2-2.5*r*r+15/8))];return sum(c*(a+r*b) for c,a,b in zip(w,F,E))
    return f
def echo(t):
    z=np.load(D+'/../convex_proof_2/echo.npz');x=z['x'];C=CubicSpline(x,z['h'][t]);a,b=float(C(1.)),float(C(1.,1));return lambda r:np.where(r<=1,C(np.minimum(r,1.)),a+b*(r-1)*np.exp(-2*(r-1)**2))
for t in range(8): L['echo%d'%t]=(2.,echo(t))
for p in ((1.9444,1.8322),(1.9448,1.8328),(1.9434,1.8322)): L['fam%.4f_%.4f'%p]=(7.,fam(*p))
import importlib.util
_s=importlib.util.spec_from_file_location('refcma',D+'/../review_scan/cma.py');_o=os.getcwd()
os.chdir(D+'/../review_scan');refcma=importlib.util.module_from_spec(_s);_s.loader.exec_module(refcma);os.chdir(_o)
for p in sorted(glob.glob(D+'/../review_scan/best/*_[EM]_*.npy')):
    n=os.path.basename(p)[:-4];b=n.split('_')[0];L['ref_'+n]=(None,(lambda v,b=b,x=np.load(p):x@refcma.basis(b,v)),b)
def grid(k,N,c=None,eps=None,ex=.374):
    l=L[k]
    if l[0] is None: return refcma.vgrid(l[2],N)
    R=l[0]
    if c is not None: return dn.grid(R,N,c,.3*eps**ex,.7)
    return dn.grid(R,N,1.,.01,.4) if k[:3] in('pow','log') else np.linspace(0,R,N)
def centre(k,last,N=501):
    ex=1/2.87742 if k[:4]=='echo' or k[:3]=='fam' else .374;v=grid(k,N);c=None
    for e in 10.**-np.arange(2,1-np.log10(last)):
        if c is not None: v=grid(k,N,c,e,ex)
        h=L[k][1](v+1e-300);t=thr(v,h);K=dn.run(v,h*t*(1-e))[2];i=min(int(np.nanargmax(K)),N-2);p=np.polyfit(v[i-1:i+2]-v[i],K[i-1:i+2],2);c=float(np.clip(v[i]-p[1]/2/p[0],v[i-1],v[i+1])) if p[0]<0 else float(v[i])
    return c,ex
