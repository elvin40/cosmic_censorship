"""Decisive test: data in K' (w0=.05, beta=.5) evolved with flow.py over H; image tested in K' at t0+H; growth of m'(1). usage: attack.py name n rays basis(0/1)"""
from flow import *; import time
nm,n,N,bas=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); T=time.time(); b=Bg(nm,n); c=Cone(b,N); X=c.X; x0=c.x0; rng=np.random.default_rng(1); R=[]; L=[]
def add(name,f): R.append(np.clip(f,-1,1)); L.append(name)
l=np.log(np.maximum(X,1e-12)); add('comparison function',0*X)
for w in (1.,.3,.1,.03,.01):
    for k in range(24):
        g=np.arange(-14,.1+w,w); z=rng.uniform(-1,1,len(g)); z=np.sign(z) if k%2 else z; add('random, width %g in log x'%w,np.interp(l,g,z))
for k in range(24): add('random sign on each ray',rng.choice([-1.,1.],len(X)))
for x1 in (1e-3,1e-2,.3*x0,.9*x0,1.02*x0,.3,.373,.6,.9,.99,.999,1-1e-5):
    for w in (.1,.01,.001):
        for s in (1,-1): add('bump at x=%.5g, relative width %g'%(x1,w),s*np.exp(-((X-x1)/(w*min(x1,1-x1 if x1>.5 else x1)))**2))
    for s in (1,-1): add('jump at x=%.5g'%x1,s*np.sign(X-x1)); add('step at x=%.5g'%x1,s*(X>x1))
for s in (1,-1): add('extreme constant',s+0*X); add('core +, outer -',s*np.where(X<=x0,1,-1.))
tV=fields(b.at(0),X,b_V(b.at(0),X)); 
with np.errstate(all='ignore'): rv=np.nan_to_num(tV[4][:,0]/tV[5][:,0])
for s in (1,-1): add('displaced toward the shift',s*np.where(X>=x0,np.sign(rv-c.rho(np.maximum(X,x0))),np.sign(tV[4][:,0]))*1.)
for e in (1e-2,1e-3,1e-4): add('core tau constant down to x=%g'%e,np.where(X<x0,np.where(X>e,1.,(X/e)),0))
P,_=c.data(np.array(R).T); Tr=[]
xi=c.xi
def cb(j,x,Q):
    if j%max(1,n//60)==0 or j<12:
        i,Xg,Pg=grid(x,Q); F=fields(b.at(2*j),Xg,Pg); q=Xg>=xi[j]; Tr.append((F[5][q]*np.sign(F[5][-1])).min(0)/abs(F[5][-1]))
X1,P1=evolve(b,X,P,cb); do,dc,g,mm=c.test(X1,P1); L=np.array(L); mt=np.min(Tr,0); rate=np.log(np.abs(g))/b.H
print('data %d; largest image/bound: outer %.4f (%s), core %.4f (%s); growth rate of m(1): min %.4f (%s) max %.4f; sign preserved %s; min over sampled times of m/m(1) on x>=x_i: %.3f; %.0fs'%(len(L),do.max(),L[do.argmax()],dc.max(),L[dc.argmax()],rate.min(),L[rate.argmin()],rate.max(),(g>0).all(),mt.min(),time.time()-T))
for k in dict.fromkeys(L): q=L==k; print('   %-40s outer %.4f core %.4f rate >= %.4f'%(k,do[q].max(),dc[q].max(),rate[q].min()))
# near the shift: psi'+cV with large c, image reduced by its own best multiple of V
Vx=b_V(b.at(0),X)
for cc in (1e2,1e4):
    A=np.c_[P[:,1:6]+cc*c.mi*Vx,Vx]; X2,P2=evolve(b,X,A); q=P2[:,:5]-cc*c.mi*P2[:,5:]; print('   shifted by %g m_i V, same multiple removed: outer %.4f core %.4f'%((cc,)+tuple(v.max() for v in c.test(X2,q)[:2])))
if bas:
    # full linearization: every single-ray perturbation; sup over all data by the l1 norm (constraint dm_i=0 built into data() by projection)
    c.w0=1e-5; M=len(X); r=np.eye(M); i=c.i; ker=cum_row(X[:i+1],2*(c.th*c.B)[:i+1])
    r0,_=c.data(np.zeros((M,1))); Q=np.zeros((M,M)); 
    for k in range(0,M,200): Q[:,k:k+200]=(lin(c,r[:,k:k+200]) if False else 0)
    # explicit linear map: core column e_k -> tau=beta m_i e_k ; outer column -> drho=e_k
    t=np.zeros((M,M)); t[np.arange(i),np.arange(i)]=BETA*c.mi; l=np.log(X[i:]); d=np.diff(l); f=2*c.th[i:]; mo=c.m[i:]; ro=c.rho(X[i:]); no=M-i
    S=np.zeros((no,no)); 
    for k in range(no):
        e=np.zeros(no); e[k]=1; I=np.r_[0,np.cumsum(d*((f*e)[1:]+(f*e)[:-1])/2)]; dm=mo*I; tt=mo*e+ro*dm; t[i+(k==0 and 0):,i+k]=np.r_[tt]
    X3,P3=evolve(b,X,np.c_[psi_of(X,t),c.ps]); o=b.at(2*n); F=fields(o,X3,P3); t3,m3=F[4],F[5]; q=X3>=c.xi[-1]; j0=np.where(q)[0]; r3=t3[:,-1]/np.where(m3[:,-1]==0,1,m3[:,-1])
    Z=(t3[q,:-1]-r3[q,None]*m3[q,:-1])/m3[q,-1:]; ei=np.array([np.interp(c.xi[-1],X3,m3[:,k]) for k in range(M+1)]); W=(t3[~q,:-1]-t3[~q,-1:]*ei[:-1]/ei[-1])/ei[-1]/BETA
    kk=np.zeros(M); kk[:i]=ker[:i]
    def nrm(z): # l1 norm modulo the constraint row, weighted median
        s=kk!=0; y=z[s]/kk[s]; w=abs(kk[s]); u=np.argsort(y); mu=y[u][np.searchsorted(np.cumsum(w[u]),w.sum()/2)]; return z-mu*kk
    Zc=np.array([nrm(z) for z in Z]); Wc=np.array([nrm(z) for z in W]); a1,a2=abs(Zc).sum(1),abs(Wc).sum(1); print('linearized sup over all grid data: outer %.4f at x=%.3f, core %.4f at x=%.4f; single ray max %.2e'%(a1.max(),X3[j0[a1.argmax()]],a2.max(),X3[~q][a2.argmax()],abs(Z).max()))
    # growth functional: worst decrease of log m(1), first order
    G=m3[-1,:-1]/m3[-1,-1]-np.r_[np.zeros(i),(t*0)[0,i:]]; dm0=np.array([0.]*i+[np.sum(0) for _ in range(no)]); 
    for k in range(no): e=np.zeros(no); e[k]=1; dm0[i+k]=np.sum(d*((f*e)[1:]+(f*e)[:-1])/2)
    gl=nrm(G-dm0); lg=abs(gl).sum(); print('growth: largest first-order decrease of log growth at w0=.05: %.4f, i.e. rate >= %.4f'%(W0*lg,np.log(abs(c.z))/b.H-W0*lg/b.H))
    c.w0=W0; ra=[]
    for z in (Zc[a1.argmax()],Wc[a2.argmax()],gl): ra+=[np.sign(z),-np.sign(z)]
    P4,_=c.data(np.array(ra).T); X4,P5=evolve(b,X,P4); do,dc,g,mm=c.test(X4,P5); print('worst data (sign vectors) at w0=.05, exact ratios: outer',np.round(do,4),'core',np.round(dc,4),'rate',np.round(np.log(abs(g))/b.H,4)); print('%.0fs'%(time.time()-T))
