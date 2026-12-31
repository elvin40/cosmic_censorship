# split I into parts and minimize modified functionals
import numpy as np
from gform import nodes,mats
from scipy.optimize import minimize
def parts(e):
    e=np.asarray(e,float);n=len(e)-1;a,b,w=nodes(e);ii=np.arange(n);N=['PS','PJ2+Ppd','PUJ','3aPp','2a2Pp/d'];out={k:np.zeros((n*n,n*n)) for k in N}
    for c in range(0,len(a),3000):
        s=slice(c,c+3000);A,B=a[s],b[s];d=B-A;P,Q=mats(A,B,e);w1=w[s]/d**2;PP=(P.reshape(len(A),-1)*w1[:,None]).T
        lo=np.clip(e[:-1][None],A[:,None],B[:,None]);hi=np.clip(e[1:][None],A[:,None],B[:,None]);l=hi-lo;U=l/d[:,None]
        S=np.zeros_like(P);S[:,ii,ii]=(hi**3-lo**3)/3-(A**2)[:,None]*l
        gb=((B[:,None]>e[:-1][None])&(B[:,None]<=e[1:][None])).astype(float);p=(gb-U);p=p[:,:,None]*p[:,None,:]
        # int_a^b J = sum l_k (b - mid_k)
        J1=l*(B[:,None]-(lo+hi)/2);UJ=-A[:,None,None]*(U[:,:,None]*J1[:,None,:]+J1[:,:,None]*U[:,None,:])
        f=lambda c:c[:,None,None]
        T={'PS':S,'PUJ':UJ,'3aPp':f(3*A*d*d)*p,'2a2Pp/d':f(2*A*A*d)*p};T['PJ2+Ppd']=Q-sum(T.values())
        for k in N: out[k]+=PP@T[k].reshape(len(A),-1)
    return out,(e[1:]**2-e[:-1]**2)/2-e[0]*np.diff(e)
def sym(I,n):
    T=(I+I.T).reshape(n,n,n,n)/2;T=(T+T.transpose(0,2,1,3)+T.transpose(0,3,2,1))/3;T=(T+T.transpose(1,0,2,3))/2;T=(T+T.transpose(0,1,3,2))/2;return T.reshape(n*n,n*n)
def minim(I,k,tr=6,seed=0,y0=None):
    n=len(k);M=sym(I,n);sk=1/np.sqrt(k);rng=np.random.default_rng(seed)
    def f(y):
        g=y*sk;v=np.outer(g,g).ravel();Mv=M@v;K=y@y;F=v@Mv;return F/K**2,4*(Mv.reshape(n,n)@g)*sk/K**2-4*F*y/K**3
    best=None
    for t in range(tr):
        y=rng.standard_normal(n) if t%2 else np.abs(rng.standard_normal(n));y*=np.exp(-((np.arange(n)-rng.uniform(0,n))/ (n/5))**2)
        r=minimize(f,y/np.linalg.norm(y),jac=True,method='BFGS',options={'maxiter':2000,'gtol':1e-8})
        if best is None or r.fun<best.fun:best=r
    return best.fun,best.x/np.linalg.norm(best.x)*sk
val=lambda I,g:float(np.outer(g,g).ravel()@I@np.outer(g,g).ravel())
if __name__=='__main__':
    for lam in (0,1):
        n=22;r=1.6;e=np.concatenate([[0],r**np.arange(n)])/r**(n-5) if lam==0 else np.geomspace(1,300,n+1)
        T,k=parts(e);I=sum(T.values());c,g=minim(I,k);print('lam',lam,'min I/K^2 %.4f'%c,{q:round(val(T[q],g)/(k@g**2)**2,4) for q in T})
        for name,cf in {'no a2':(1,1,1,1,0),'half a2':(1,1,1,1,.5),'no 3a':(1,1,1,0,1),'PS only+24':(1,1,0,0,0),'half 3a':(1,1,1,.5,1),'noPUJ no 3a':(1,1,0,0,1)}.items():
            c,g=minim(sum(a*b for a,b in zip(cf,T.values())),k);print('  ',name,'%.4f'%c,flush=True)
