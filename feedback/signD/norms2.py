"""Approach 5. Half the time mean of the two largest values of the generator's quadratic form, for time-dependent norms
N_t(f)=int gamma q Theta^2 dx + sum_j k_j(t) <u_j,f>^2/<u_j,u_j>, q=exp(l), u_j in {h, D=h-(1-x)h_x} (background vectors). k_j>-1/2 (norm stays positive).
l and log-type parameters carry the harmonics 1,cos,sin of period H. Background only: no linear flow is solved."""
from core import *; from scipy.linalg import eigh; from scipy.optimize import minimize; from multiprocessing import Pool
class N2:
    def __init__(s,b,Dl,nt=16,Xs=9.):
        s.b,B=b,basis(b.G.xi,Dl,Xs); T=b.x[:,None]*b.E1; s.TB=T@B; s.I=np.abs(b.C[-1]*b.e); s.x,s.xi=b.x,b.G.xi; s.h=h=2e-3; s.J=[]; al=b.alt
        U=lambda t:(lambda w:np.array([T@w,T@(w-b.D@w)]).T)(b.wt(t))
        for k in range(nt):
            t=b.t0+(k+.5)*b.H/nt; s.J.append((t,[(tt,b.co(tt)['gam'],U(tt)) for tt in (t-h,t,t+h)],T@(b.L(t)@B)))
        s.alt=al
    def har(s,p,t): w=2*np.pi/s.b.H; return p[0]+(p[1]*np.cos(w*t)+p[2]*np.sin(w*t) if s.alt else 0)
    def form(s,p,t,gam,U):
        f=[s.x,s.x**2,s.xi/(1+.05*s.xi)]; l=sum(s.har(p[3*j:3*j+3],t)*f[j] for j in range(3)); W=s.I*gam*np.exp(l); K=[np.exp(s.har(p[9+3*j:12+3*j],t))-.5 for j in range(2)] if len(p)>9 else []
        R=[(k/(W*U[:,j]**2).sum(),W*U[:,j]) for j,k in enumerate(K)]; return W,R
    def loc(s,p,t):
        """sup_x of the local rate 1/2[1+m+(log gamma)_t+q_t/q-(gamma-x)q_x/q]: bottom of what narrow bumps reach; lambda_1, lambda_2 of the full form are at least this"""
        c=s.b.co(t); h=s.h; f=[s.x,s.x**2,s.xi/(1+.05*s.xi)]; fx=[0*s.x+1,2*s.x,None]; dl=sum((s.har(p[3*j:3*j+3],t+h)-s.har(p[3*j:3*j+3],t-h))/2/h*f[j] for j in range(3)); e=s.b.e; tr=(1-c['rho'])*(s.har(p[0:3],t)*e+s.har(p[3:6],t)*2*s.x*e+s.har(p[6:9],t)/(1+.05*s.xi)**2)
        lg=(np.log(s.b.co(t+h)['gam'])-np.log(s.b.co(t-h)['gam']))/2/h; return .5*(1+c['m']+lg+dl-tr)[:-3].max()
    def lim(s,p): L=np.array([s.loc(p,J[0]) for J in s.J]); w=s.S(p,False); return (np.maximum(w[:,0],L).mean()+np.maximum(w[:,1],L).mean())/2,L.mean()
    def S(s,p,mean=True):
        out=[]
        for t,Q,LB in s.J:
            G=[]
            for tt,gam,U in Q:
                W,R=s.form(p,tt,gam,U); g=s.TB.T@(W[:,None]*s.TB)
                for k,v in R: a=s.TB.T@v; g=g+k*np.outer(a,a)
                G.append((g,W,R))
            g,W,R=G[1]; A=s.TB.T@(W[:,None]*LB)
            for k,v in R: A=A+k*np.outer(s.TB.T@v,v@LB)
            A=(A+A.T)/2+(G[2][0]-G[0][0])/4/s.h; m=len(A); out.append(eigh(A,g,eigvals_only=True,subset_by_index=[m-3,m-1])[::-1])
        return np.array(out).mean(0) if mean else np.array(out)
    def val(s,p):
        if max(abs(np.asarray(p)))>12 or p[6]<-.8+abs(p[7])+abs(p[8]): return 1e3
        try: return s.lim(p)[0]
        except Exception: return 1e3
def job(nm):
    f=HERE+'/norms2_%s.json'%nm.replace(' ','_')
    b=make(nm,8.,.04); q=N2(b,.2,16,7.); css=not b.alt; idx=[0,3,6,9,12] if css else list(range(15)); full=lambda y:np.put(z:=np.zeros(15),idx,y) or z
    p0=np.zeros(15); p0[[9,12]]=np.log(.5); base=q.val(p0); best=(base,p0); g=f.replace('norms2','norms')
    if os.path.exists(g): o=np.array(json.load(open(g))['p']); best=min(best,(q.val(o),o),key=lambda u:u[0])
    if os.path.exists(f): o=json.load(open(f)); best=(o['val'],np.array(o['p']))
    rng=np.random.default_rng(0)
    for it in range(8):
        y0=best[1][idx]+rng.normal(size=len(idx))*(.4 if it%2 else 0); r=minimize(lambda y:q.val(full(y)),y0,method='Nelder-Mead' if it%2==0 else 'Powell',options=dict(maxfev=700))
        if r.fun<best[0]: best=(r.fun,full(r.x)); json.dump(dict(name=nm,base=base,val=best[0],p=list(best[1])),open(f,'w'))
    o=[]
    for d,Dl,nt in ((.04,.2,16),(.04,.2,32),(.025,.13,32),(.0125,.065,24),(.0085,.045,16)):
        b=make(nm,8.,d); q=N2(b,Dl,nt,7.); w=q.lim(best[1]); u=q.lim(p0); o.append((d,Dl,nt)+tuple(round(float(y),3) for y in u+w))
    return nm+' base %.3f best %.3f | (d,Dl,nt,plain,its local sup,best,its local sup): %s | p %s'%(base,best[0],o,np.round(best[1],2))
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap_unordered(job,['path 1','path 0.8','css 0.57613','css 0.69688','css 0.76559','css 0.3333333333'],1): print(r,flush=True)
