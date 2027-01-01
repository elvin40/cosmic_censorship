"""Triviality test for (J3). The same construction (axis = exact adjoint solution b, weight |b/v| regularized, v = exact direct solution, cone constant carried step by step, start 0.40, 36 steps of T/48, then 12 steps as one map) for random periodic linear systems with a simple dominant multiplier.
families: gauss = A(t)=G0+G1 cos+G2 sin, entries independent; volt = random smooth kernel on x in [0,1] with a multiplication part, kernel of Volterra type (y<x), no positivity; pos = volt with positive kernel.
b_K = v_0 = a random vector u, as h_x in the report (not the eigenvectors). Axis 'rand' = fixed random axis at each time (control of the control).  usage: auto.py"""
from lib import *; from scipy.linalg import expm
rng=np.random.default_rng(5); d=40; K=48
def smooth(a,x,sg=.05): W_=np.exp(-.5*((x[:,None]-x[None])/sg)**2); return np.sqrt(W_@(a*a)/W_.sum(1))
def system(kind):
    x=(np.arange(d)+.5)/d
    if kind=='gauss': Gs=[rng.normal(size=(d,d))/np.sqrt(d) for _ in range(3)]; return lambda t:Gs[0]+Gs[1]*np.cos(2*np.pi*t)+Gs[2]*np.sin(2*np.pi*t)
    c=rng.normal(size=(3,5,5)); m=rng.normal(size=(3,4)); P=np.array([np.cos(np.pi*k*x) for k in range(5)]); Q=P[:4]
    def A(t):
        q=np.array([1,np.cos(2*np.pi*t),np.sin(2*np.pi*t)]); k=np.einsum('a,aij,im,jn->mn',q,c,P,P)*(x[:,None]>x[None]); k=abs(k) if kind=='pos' else k; D_=np.diag((q@m)@Q); T=(np.diag(np.ones(d-1),1)-np.eye(d))*d*.5   # transport to the left with speed 1/2
        return 6*k/d+.5*D_+T
    return A
def chain(S,b,v,w,g0=.4,cut=36):
    """first and last cone: axis b_0, weight w_0 (as in the report)"""
    r=np.sqrt(np.array(w)); mn=[g0]; cs=0; A=1/(g0*(b[0]**2/w[0]).sum()); P=np.eye(d); P1=np.eye(d)
    for m in S[:cut]: P1=m@P1
    for m in S[cut:]: P=m@P
    u=lambda k:un(b[k]/r[k]); last=r[0][:,None]*P/r[cut][None]; end=lambda g:maxexit(last,u(cut),u(0),g,Id(d)) if g>1e-5 else 0.
    for k in range(cut):
        X=r[k+1][:,None]*S[k]/r[k][None]; ba=b[k]/r[k]; q=un(ba); ker=X-np.outer(X@q,q); cs+=np.log(np.linalg.norm(ker,2))-np.log(np.linalg.norm(X@(r[k]*v[k]))/np.linalg.norm(r[k]*v[k])); A=minA(X.T@X,ba,A); bc=b[k+1]/r[k+1]; mn.append(1/(A*(bc@bc)))
    X=r[cut][:,None]*P1/r[0][None]; bc=b[cut]/r[cut]; one=1/(minA(X.T@X,b[0]/r[0],1/(g0*(b[0]**2/w[0]).sum()))*(bc@bc)); return mn[-1],end(mn[-1]),cs,end(one)
def run(kind,gapT):
    """period chosen so that (rate1-rate2)*T = gapT: A is rescaled"""
    F=system(kind); 
    def maps(s): return [expm(s/K*F((k+.5)/K)) for k in range(K)]
    def gap(s):
        P=np.eye(d)
        for M in maps(s): P=M@P
        e=np.linalg.eigvals(P); e=e[np.argsort(-abs(e))]; return np.log(abs(e[0])/max(abs(e[1]),1e-300)),abs(e[0].imag)<1e-9*abs(e[0])
    s=None
    for t in np.arange(.5,40,.5):
        g,r=gap(t)
        if r and g>=gapT: s=t; break
    if s is None or g>gapT*1.4: return None
    S=maps(s); u=rng.normal(size=d); u=smooth(u,np.arange(d)/d,.08)*np.sign(np.cos(7*np.arange(d)/d)) if kind!='gauss' else u
    b=[None]*(K+1); b[K]=un(u); v=[un(u)]
    for k in range(K-1,-1,-1): b[k]=S[k].T@b[k+1]
    for k in range(K): v.append(S[k]@v[-1])
    w=[]
    for k in range(K+1):
        B,V=abs(b[k])/abs(b[k]).max(),abs(v[k])/abs(v[k]).max(); w.append((B+1e-3)/(V+1e-3) if kind=='gauss' else (smooth(B,np.arange(d)/d)+1e-3)/(smooth(V,np.arange(d)/d)+1e-3))
    G,e,cs,o=chain(S,b,v,w); return G,e,cs,g,o
if __name__=='__main__':
    for kind in sys.argv[1:]:
        for gT in (3.,5.,7.,10.):
            o=[]; n=0
            while len(o)<24 and n<150:
                n+=1; r=run(kind,gT)
                if r: o.append(r)
            if not o: print(kind,gT,'no system'); continue
            o=np.array(o); print('%-5s gap*T %.0f to %.0f (%d systems): cycle closes (end > 0.40): %.2f | end: median %.2f, quartiles %.2f %.2f | at the entry of the last map: median %.2f, smallest %.3f | log contraction on ker b over the steps: median %.2f | rest as ONE map: closes %.2f, end median %.2f'%(kind,gT,1.4*gT,len(o),(o[:,1]>.4).mean(),np.median(o[:,1]),*np.quantile(o[:,1],[.25,.75]),np.median(o[:,0]),o[:,0].min(),np.median(o[:,2]),(o[:,4]>.4).mean(),np.median(o[:,4])),flush=True)
