"""Local search for a violation of convexity of (v-y-r)^(1/2): R = S S''/S'^2 along h+t*delta must be >= 1/2 at all labels (concavity of r needs S''>=0). S=v-y-r=int(1-lam). Data: x*threshold*profile, 12 functions (cos, or log-spaced), direction delta free in the same span. R=1/2 is attained for weak fields along delta=h, so the objective is (R-1/2)/S_max with S_max=(V-r at arrival)/V. Re-evaluated at 2x and 4x grids."""
from flds import *;import sys
from multiprocessing import get_context
def S(v,h):
    B=base(v,h)
    if B is None: return None
    w=np.nan_to_num(-np.expm1(-B['K']));s=np.zeros_like(w);s[:,1:]=np.cumsum((w[:,1:]+w[:,:-1])/2*np.diff(v),axis=1);return s
def bas(b,v): return np.array([np.cos(np.pi*k*v)/(1+k)**.5 for k in range(1,13)]) if b=='cos' else np.array([np.tanh(np.log((v+1e-12)/c)/.5) for c in np.geomspace(1e-5,.9,12)])
def gr(b,N): return np.linspace(0,1,N) if b=='cos' else np.r_[0,np.geomspace(1e-7,1,N-1)]
def obj(b,N,c,x,ret=0):
    v=gr(b,N);F=bas(b,v);h=c[0]@F;d=c[1]@F;h=h*thr(v,h,1e-5)*x;d=d/np.ptp(d)*np.ptp(h)*3e-2*(1-x)**.5;q=[S(v,z) for z in (h+d,h-d,h)]
    if any(a is None for a in q): return (9.,)*4 if ret else 9.
    s1=(q[0]-q[1])/2;s2=q[0]+q[1]-2*q[2];m=(q[2]>1e-7)&np.triu(np.ones((N,N),bool),max(2,N//40));m[0]=False;Rr=np.where(m,(q[2]*s2/(s1**2+1e-10*q[2]**2)-.5)/q[2].max(),9.);conc=np.where(m,s2/q[2],9.).min();i=np.unravel_index(Rr.argmin(),Rr.shape);return (float(Rr.min()),float(conc),float(v[i[0]]),float(v[i[1]])) if ret else Rr.min()
def ch(a):
    b,x,sd=a;g=np.random.default_rng(sd);N=121;c=g.normal(size=(2,12));y=obj(b,N,c,x);sg=.3
    for _ in range(350):
        e=c+sg*np.abs(c).max(1,keepdims=True)*g.normal(size=(2,12))*(g.random((2,12))<.35);z=obj(b,N,e,x)
        if z<y: y,c=z,e;sg*=1.2
        else: sg=max(sg*.95,.01)
    return a,round(float(y),4),[tuple('%.3g'%t for t in obj(b,k,c,x,1)) for k in (241,481)]
if __name__=='__main__':
    with get_context('fork').Pool(6) as p:
        for r in p.imap_unordered(ch,[(b,x,s) for s in range(2) for b in ('cos','log') for x in (.4,.8,.97)]): print('basis,x,seed',*r[:2],'| finer grids: ((R-1/2)/Smax, min S\'\'/S, y, v)',r[2],flush=True)
