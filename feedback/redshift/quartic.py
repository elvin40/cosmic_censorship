"""Weak field, flat labels: K = s^2 K2 + s^4 K4 at arrival of ray x. Formulas of REDSHIFT.md 5.2. Check against the evolution code, then minimize K4/K2^2.
Trapezoid on labels y,w in [0,x], n nodes; H = data."""
from red import *
from scipy.optimize import minimize
def ct(F,d):                                             # cumulative trapezoid along axis 1 from the diagonal; F[y,w]=0 for w<y
    n=len(F);C=np.zeros_like(F);C[:,1:]=np.cumsum((F[:,1:]+F[:,:-1])/2,axis=1)*d;return C-np.diag(C)[:,None]
def K24(H,d):
    n=len(H);i=np.arange(n);r=(i[None]-i[:,None])*d;U=r>0;ri=np.where(U,1/np.where(U,r,1),0.);tri=r>=0
    A=ct(np.broadcast_to(H,(n,n)).copy(),d)*ri;A[i,i]=H;th=(H[None]-A)*tri
    P=ct(th**2,d)*tri;q=P*ri**2                          # d K2/dy = P/r^2
    def cy(F): C=np.zeros_like(F);C[1:]=np.cumsum((F[1:]+F[:-1])/2,axis=0)*d;return C*tri
    K=cy(q);R2=ct(K,d)*tri;h1=cy(q*th);p1=ct(h1-K*H[None],d)*ri*tri+A*R2*ri;t1=(h1-p1)*tri;t1[i,i]=0   # r=x-y-s^2 R2
    G2=ct(th**2*ri,d)*tri;Kd=np.diag(K)
    q4=ri**2*(-Kd[:,None]*P+2*P*R2*ri+ct(th**2*(G2-K)+2*th*t1,d)*tri)
    return K[:,-1][-1],q4.sum(0)[-1]*d,K,cy(q4)
if __name__=='__main__':
    f=lambda r:gauss(r,1.,.5)
    for n in (201,401,801):
        x=np.linspace(0,2.,n);a=K24(f(x),x[1]);print(n,'K2 %.6f K4 %.6f ratio %.4f'%(a[0],a[1],a[1]/a[0]**2))
    N=4000;r=grid(4.,N);j=N//2-1
    k=[q(r,s*f(r))[6][j]/s**2 for s in (.04,.08)];print('evolution: K2 %.6f K4 %.6f'%((4*k[0]-k[1])/3,(k[1]-k[0])/(.08**2-.04**2)))
    def obj(a,B,d): z=K24(a@B,d);return z[1]/z[0]**2
    for m in (4,8,14):
        for sd in range(3):
            g=np.random.default_rng(sd);res=[]
            x=np.linspace(0,1,81);B=np.array([np.cos(np.pi*k*x) for k in range(1,m+1)])/np.arange(1,m+1)[:,None]**.5
            s=minimize(obj,g.normal(size=m),args=(B,x[1]),method='BFGS',options=dict(maxiter=150))
            fine=[]
            for n in (161,321): xx=np.linspace(0,1,n);fine.append(obj(s.x,np.array([np.cos(np.pi*k*xx) for k in range(1,m+1)])/np.arange(1,m+1)[:,None]**.5,xx[1]))
            print('modes',m,'seed',sd,'min K4/K2^2 = %.4f'%s.fun,'finer',np.round(fine,4),flush=True)
