"""Explicit closed sphere for (eps,c); null expansions by finite differences of the embedding (independent of trap.expansions; metric re-typed).
Slice r=1+x^T A x. Tube-and-caps: q=q2 exp(-T(1-sin al)), zeta(al)=zeta0-4T int q^4 sin al, sigma=h(x)+zeta; caps q<q1: zeta=const."""
import numpy as np, json, sys
from trap import split, cones
def metric(P,e,c):
    r,x,y=P[...,0],P[...,1],P[...,2]; S=(e+c)*x*x+(e-c)*y*y; D=r*r+S*S; L=(r+e*S)/D; o=0*r
    W=np.stack([o+1,-2*(e-c)*y,2*(e+c)*x,o],-1); B=np.stack([o,o,-4*((e+c)*x**3/3+(e-c)*x*y*y),o+1],-1)
    g=.5*(W[...,:,None]*B[...,None,:]+B[...,:,None]*W[...,None,:])+L[...,None,None]*B[...,:,None]*B[...,None,:]; g[...,1,1]+=D; g[...,2,2]+=D; return g
def expans(E,a,b,ep,cc,A,h=1e-3,cap=False):
    f=lambda i,j:E(a+i*h,b+j*h); P=f(0,0); Pa=(f(1,0)-f(-1,0))/2/h; Pb=(f(0,1)-f(0,-1))/2/h; Paa=(f(1,0)+f(-1,0)-2*P)/h**2; Pbb=(f(0,1)+f(0,-1)-2*P)/h**2; Pab=(f(1,1)-f(1,-1)-f(-1,1)+f(-1,-1))/4/h**2
    g=metric(P,ep,cc); G=np.linalg.inv(g); dg=np.zeros(g.shape+(4,))
    for k in range(3):
        d=np.zeros(P.shape); st=1e-5*(1+np.abs(P[...,k])); d[...,k]=st; dg[...,k]=(metric(P+d,ep,cc)-metric(P-d,ep,cc))/(2*st)[...,None,None]
    lo=.5*(dg+dg.swapaxes(-1,-2)-np.moveaxis(dg,-1,-3)); e=np.stack([Pa,Pb],-2); hh=np.einsum('...ia,...ab,...jb->...ij',e,g,e); hi=np.linalg.inv(hh)
    acc=hi[...,0,0,None]*Paa+2*hi[...,0,1,None]*Pab+hi[...,1,1,None]*Pbb+np.einsum('...am,...mbc,...ij,...ib,...jc->...a',G,lo,hi,e,e)
    dw=np.concatenate([np.ones(P.shape[:-1]+(1,)),-2*P[...,1:3]@A,np.zeros(P.shape[:-1]+(1,))],-1); up=np.einsum('...ab,...b->...a',G,dw); N2=np.sum(up*dw,-1)
    # normal component inside slice: outward unit nu; future unit T=up/sqrt(-N2) (r-R decreases)
    T=up/np.sqrt(-N2)[...,None]; dot=lambda u,v:np.einsum('...a,...ab,...b->...',u,g,v)
    nu=P-np.array([1.,0,0,0]); nu=nu*np.array([0,1,1,2]); c=np.einsum('...ij,...ja,...ab,...b->...i',hi,e,g,nu); nu=nu-np.einsum('...i,...ia->...a',c,e); nu=nu+dot(nu,T)[...,None]*T; nu=nu/np.sqrt(dot(nu,nu))[...,None]
    HT,Hn=dot(acc,T),dot(acc,nu); return -(HT+Hn),-(HT-Hn),N2.max(),np.linalg.eigvalsh(hh).min()
def sphere(p,ep,cc,q1,T,n=60):
    A,Q,h4,h2=split(p,ep,cc); q2=q1*np.exp(T); al=np.linspace(0,np.pi,4001); q=lambda a:q2*np.exp(-T*(1-np.sin(a)))
    from scipy.interpolate import CubicSpline
    dz=CubicSpline(al,-4*T*q(al)**4*np.sin(al)).antiderivative(); mid=dz(np.pi/2)
    def emb(X,ze):
        x,y=X[...,0],X[...,1]; R=1+np.einsum('...i,ij,...j',X,A,X); h=-R*R/4+h4[0]*x**4+h4[1]*x**3*y+h4[2]*x*x*y*y+h4[3]*x*y**3+h4[4]*y**4+h2[0]*x*x+h2[1]*x*y+h2[2]*y*y
        return np.stack([R,x,y,h+ze],-1)
    Li=np.linalg.inv(np.linalg.cholesky(Q).T)
    ring=lambda b:np.stack([np.cos(b),np.sin(b)],-1)@Li.T
    # sigma enters no metric coefficient: subtract the local value (Gauss quadrature) to avoid cancellation
    gx,gw=np.polynomial.legendre.leggauss(5)
    def band(a,b):
        d=a-a0; I=sum(w/2*(-4*T*q(a0+d*(1+x)/2)**4*np.sin(a0+d*(1+x)/2)) for x,w in zip(gx,gw))*d
        return emb(q(a)[...,None]*ring(b),I)
    top=dz(0.)-mid; bot=dz(np.pi)-mid; o=[]
    a,b=np.meshgrid(np.linspace(.004,np.pi-.004,n*4),np.arange(n)*2*np.pi/n,indexing='ij'); a0=a; o.append(('band',expans(band,a,b,ep,cc,A)))
    for nm,z in (('top cap',top),('bottom cap',bot)):
        xx=np.linspace(-1,1,2*n+1)*q1; u,v=np.meshgrid(xx,xx,indexing='ij'); m=u*u+v*v<=q1*q1; u,v=u[m],v[m]; E=lambda s,t:emb(np.stack([s,t],-1)@Li.T,0*s); o.append((nm,expans(E,u,v,ep,cc,A)))
    return o,(top,bot,q2)
if __name__=='__main__':
    R=json.load(open('trap_scan_2_5.json'))
    for key in sys.argv[1:]:
        d=R[key]; best=None
        for T in (1,1.5,2,3,4,6):
            for q1 in (.5,1,2,4):
                o,info=sphere(np.array(d['p']),d['eps'],d['c'],q1,T,24); m=max(max(v[0].max(),v[1].max()) for _,v in o)
                w=max((np.maximum(v[0],v[1])/(abs(v[0])+abs(v[1]))).max() for _,v in o)
                if best is None or w<best[0]: best=(w,m,q1,T)
            if best[0]<-.1: break
        o,info=sphere(np.array(d['p']),d['eps'],d['c'],best[2],best[3],60); print(key,'c',round(d['c'],4),'q1,T',best[2:],'max theta_out/(|out|+|in|)',[f'{(v[0]/(abs(v[0])+abs(v[1]))).max():.3g}' for _,v in o],'theta_in',[f'{(v[1]/(abs(v[0])+abs(v[1]))).max():.3g}' for _,v in o],'slice N2<0',all(v[2]<0 for _,v in o),'surface spacelike',all(v[3]>0 for _,v in o),'caps sigma',np.round(info,2),flush=True)
