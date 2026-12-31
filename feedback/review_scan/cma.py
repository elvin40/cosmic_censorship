"""Item 12: minimize over data. target 'E': kappa/(2(e^K-1)) (E needs >=1); target 'M': kappa/K = dlogK/dlogs (M3 needs >=0). kappa by central difference in log s (step 1%).
Only rays with K>=floor count. (mu,lambda)-CMA evolution strategy, code dn.py at N=500; best data re-evaluated at 1000,2000,4000 (dn.py) and 2000,4000 (../redshift/red.py, author's scheme).
Usage: cma.py basis target floor seed gens -> cma.csv (skip-if-done) and best/<name>.npy"""
import sys,os,csv,numpy as np
sys.path.insert(0,'../redshift');sys.path.insert(0,'../scan')
import dn,red
def Gs(r,c,w):
    a=np.exp(-((r-c)/w)**2);b=np.exp(-((r+c)/w)**2);return a+b-2*r/w**2*((r-c)*a+(r+c)*b)
def vgrid(b,N):
    if b=='log': return dn.grid(2.,N,1.,1e-4,.7)
    if b=='log1': return dn.grid(1.,N,1.,1e-4,.7)
    return np.linspace(0,dict(cos=1.,ker=4.,far=8.,rough=2.,two=6.)[b],N)
def basis(b,r):
    if b=='cos': return np.array([np.cos(np.pi*k*r)/k**.5 for k in range(1,17)])
    if b in('log','log1'):                                   # bumps in log distance to ray 1, plus log and power profiles
        d=r-1;l=np.log(np.abs(d)+1e-4);B=[]
        for side in ((-1,1) if b=='log' else (-1,)):
            for c in np.linspace(-8,-.5,8): B.append(np.exp(-((l-c)/.8)**2)*(1/(1+np.exp(-side*d/1e-4))))
        return np.array(B+[-l/3]+[(d*d+1e-8)**(p/2) for p in (.15,.3,.6)])
    if b=='ker':                                             # ECHOING2 4.3: phi linear in r (phi_r(0)!=0, h=A(1-2r) cut) and bumps at small radius: negative part of the kernel
        cut=lambda a:np.exp(-(r/a)**6);return np.array([Gs(r,c,w) for c,w in ((.08,.04),(.15,.05),(.25,.08),(.4,.12),(.7,.2),(1.2,.3),(2.,.4))]+[-2*r*cut(a) for a in (1.,2.,3.3)]+[np.log(r+q)*cut(3.3) for q in (.03,.1,.3)])
    if b=='far': return np.array([Gs(r,c,w) for c,w in ((.3,.15),(.6,.15),(.9,.2),(1.3,.25),(5.,.15),(5.3,.15),(5.6,.15),(6.,.3),(6.6,.3))]+[.3*np.cos(q*r)*np.exp(-((r-4)/1.5)**2) for q in (1.,3.,6.)])
    if b=='two': return np.array([Gs(r,c,w) for c,w in ((1,.3),(1.4,.2),(2.,.3),(2.5,.3),(3.,.3),(3.5,.3),(4.,.4),(4.6,.4),(5.2,.4))])
    if b=='rough': return np.array([np.sign(r-c)*np.abs(r-c)**1.05-np.sign(-c)*np.abs(c)**1.05 for c in np.linspace(.1,1.8,14)]+[np.abs(r-c)**1.05 for c in np.linspace(.15,1.75,10)])   # C^1 only
def ev(v,h,t,fl,code='dn',d=.01):
    if code=='dn': a,b,c=[dn.run(v,h*x) for x in (1-d,1+d,1.)];n=min(a[1],b[1]);K=(a[2],b[2]);K0=c[2];X=v;j0=len(v)//25
    else: r=v[1:];a,b,c=[red.q(r,h[1:]*x) for x in (1-d,1+d,1.)];n=min(a[1],b[1])-4;K=(a[6],b[6]);K0=c[6];X=r;j0=len(v)//25
    if n<=j0+3: return 1e3,0,0,-9
    k1,k2,k=K[0][j0:n],K[1][j0:n],K0[j0:n];km=np.nanmax(k)
    if not km>=fl: return 100+fl-km if np.isfinite(km) else 1e3,0,km,-9
    ka=(k2-k1)/np.log((1+d)/(1-d))
    with np.errstate(all='ignore'): s=ka/(2*np.expm1(k)) if t=='E' else ka/k
    s=np.where(k>=fl,s,1e3);i=int(np.nanargmin(s));return float(s[i]),float(X[j0+i]),float(k[i]),a[0]*10+b[0]
def cma(f,n,seed,gens,sig=.3):
    g=np.random.default_rng(seed);lam=20;mu=10;w=np.log(mu+.5)-np.log(np.arange(1,mu+1));w/=w.sum();me=1/(w@w)
    best=1e9
    for _ in range(150):
        x=g.normal(size=n)*10**g.uniform(-1.8,0);y=f(x)
        if y<best: best,m=y,x
    m0=m;sig=.3*np.abs(m).max();xb=m;C=np.eye(n);ps=pc=np.zeros(n);cs=(me+2)/(n+me+5);ds=1+cs;cc=4/(n+4);c1=2/((n+1.3)**2+me);cm=min(1-c1,2*(me-2+1/me)/((n+2)**2+me));ch=n**.5*(1-1/(4*n))
    for k in range(gens):
        D,B=np.linalg.eigh(C);D=np.sqrt(np.maximum(D,1e-14));z=g.normal(size=(lam,n));Y=(z*D)@B.T;P=m+sig*Y;F=np.array([f(p) for p in P]);o=np.argsort(F)
        if F[o[0]]<best: best,xb=F[o[0]],P[o[0]]
        y=w@Y[o[:mu]];m=m+sig*y;ps=(1-cs)*ps+np.sqrt(cs*(2-cs)*me)*(B@((B.T@y)/D));hs=np.linalg.norm(ps)<1.6*ch;pc=(1-cc)*pc+hs*np.sqrt(cc*(2-cc)*me)*y
        C=(1-c1-cm)*C+c1*np.outer(pc,pc)+cm*(Y[o[:mu]].T*w)@Y[o[:mu]];sig*=np.exp(cs/ds*(np.linalg.norm(ps)/ch-1))
    return best,xb
def job(z):
    b,t,fl,sd,gens=z;v=vgrid(b,500);B=basis(b,v);y,x=cma(lambda a:ev(v,a@B,t,fl)[0],len(B),sd,gens)
    os.makedirs('best',exist_ok=True);np.save(f'best/{b}_{t}_{fl}_{sd}.npy',x);out=[b,t,fl,sd,'%.4f'%y]
    for c,N in (('dn',1000),('dn',2000),('dn',4000),('red',2000),('red',4000)):
        v=vgrid(b,N+1);e=ev(v,x@basis(b,v),t,fl,c);out.append('%s%d: %.4f v=%.4f K=%.3f c%d'%(c,N,*e))
    return out
if __name__=='__main__':
    from multiprocessing import get_context
    F='cma.csv';done={tuple(l[:4]) for l in csv.reader(open(F))} if os.path.exists(F) else set()
    g=int(sys.argv[1]);J=[(b,t,fl,sd,g) for sd in range(int(sys.argv[2])) for t,fs in (('E',(.02,.5,1.5,3.)),('M',(.001,.3,1.5))) for fl in fs for b in ('cos','log','log1','ker','far','two','rough')]
    J=[z for z in J if tuple(str(q) for q in z[:4]) not in done]
    with get_context('fork').Pool(8) as p,open(F,'a',newline='') as fh:
        for o in p.imap_unordered(job,J): csv.writer(fh).writerow(o);fh.flush();print(o,flush=True)
