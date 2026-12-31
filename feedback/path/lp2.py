"""Search omega(phi,a) as in lp.py; cubic B-splines in phi (made even) and in y=log(1+a), interior-point solver, cutting planes."""
import sys,numpy as np; from scipy.interpolate import BSpline; from scipy.optimize import linprog
M,n1,n2,big,amax,its=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6])
Y=np.log1p(amax); K=lambda a,b,n:np.r_[[a]*3,np.linspace(a,b,n-2),[b]*3]; k1,k2=K(-M,M,2*n1),K(0,Y,n2); m1,m2=2*n1,n2
def der(kn,m,x): return [np.array([BSpline(kn,np.eye(m)[j],3)(x,nu=d) for j in range(m)]).T for d in range(3)]
def rows(ph,a,th,ze):
    k=1+a; P=[(p+(-1)**d*q)[:,:n1] for d,(p,q) in enumerate(zip(der(k1,m1,ph),der(k1,m1,-ph)))]; B=der(k2,m2,np.log1p(a))
    yt=a-ze**2; ys=th**2-a; yts=k*(th**2-a)-2*ze*(th-a*ze); o=lambda c,d,e:np.einsum('i,ij,ik->ijk',c,P[d],B[e])
    w=o(th*ze,2,0)+o(th-ze,1,0)+o(ys*ze+th*yt,1,1)+o(ys*yt,0,2)+o(yts+(a-1)*yt,0,1); return w.reshape(len(ph),-1)
def pts(n,r):
    e=lambda:np.where(r.random(n)<.5,r.integers(0,3,n)/2,r.random(n)); ph=M*np.where(r.random(n)<.1,1,r.random(n)); th=-M-ph+2*M*e(); ze=ph-M+2*M*e(); a=np.expm1(Y*np.where(r.random(n)<.05,0,r.random(n)))
    q=r.random(n)<.5; g=lambda lo,hi:np.clip(r.normal(size=n)*1.2,lo,hi); return ph,a,np.where(q,g(-M-ph,M-ph),th),np.where(q,g(ph-M,ph+M),ze)
r=np.random.default_rng(1); S=list(pts(6000,r)); N=n1*n2
for it in range(its):
    A=rows(*S); sc=np.maximum(1,abs(A).max(1)/20)
    res=linprog(np.r_[np.zeros(N),-1],A_ub=np.c_[-A,np.ones(len(A))]/sc[:,None],b_ub=(1-S[1])/sc,bounds=[(-big,big)]*N+[(None,1)],method='highs-ipm')
    if res.x is None: print('failed',res.message); break
    x,c=res.x[:-1],res.x[-1]; T=pts(100000,r); v=rows(*T)@x-(T[1]-1); w=np.argsort(v)[:1500]; print('M',M,n1,n2,'amax',amax,'it',it,'c %.4f'%c,'test min %.4f, 1%% quantile %.3f'%(v.min(),np.quantile(v,.01)),'at',[round(float(t[w[0]]),2) for t in T],'|coef| %.0f'%abs(x).max(),flush=True)
    if v.min()>.3*c>0: print('FEASIBLE on samples'); break
    S=[np.r_[p,t[w]] for p,t in zip(S,T)]
