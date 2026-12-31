"""Clean violation of (F) for target curvature -4. n=eps*e^{-2 phi} on the first cone. Three independent evaluations: respk; DK[delta] with delta phi_v = 4 e^{-4phi} phi_v (identity, one-field code mf); finite eps with the exact geodesic tanh(2n)=eps e^{-2x}, dL=sqrt(n_x^2+cosh^2 2n)dx, reference code nf (one field)."""
import sys;sys.path.append('../global_monotone')
from ct import *
import nf
from scipy.optimize import minimize
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
def phi(v,q): return q[0]*(1-1/(1+np.exp(np.clip((v-q[1])/q[2],-50,50)))) +q[3]*(1-1/(1+np.exp(np.clip((v-q[4])/q[5],-50,50))))
def D(v,q,x):
    p=phi(v,q);p=p-p[0];h=hof(v,p);t=thr(v,h[None],22);p=x*t*p;h=x*t*h;n=np.exp(-2*(p-p.min()));N=len(v)-1;_,K,k=respk(v,h[None],hof(v,n)[None],-4.,np.array([N]),np.array([N]));return k[0,0],K[0],p,h,n
if __name__=='__main__':
    best=None;v=np.linspace(0,1,161);rng=np.random.default_rng(0)
    for it in range(400):
        q=[rng.uniform(-1,1),rng.uniform(.05,.6),rng.uniform(.015,.1),rng.uniform(-1,1),rng.uniform(.3,.98),rng.uniform(.015,.1)];
        d,K,*_=D(v,q,.9)
        if K<1 and np.isfinite(d) and (best is None or d<best[0]): best=(d,q,K)
    print('random best',best);q=np.array(best[1]);q=q/np.r_[q[0],1,1,q[0],1,1]
    r=minimize(lambda q:(lambda z:z[0]/z[1] if z[1]>.02 else 9.)(D(v,np.r_[1.,q[1:]],.9)) if (abs(q[3])>.02 and abs(q[2])>.015 and abs(q[5])>.015 and .03<q[1]<.95 and .03<q[4]<.98) else 9.,q,method='Nelder-Mead',options=dict(maxfev=500));q=np.round(np.r_[1.,r.x[1:]],3);print('q',q.tolist())
    for N in (401,801,1601):
        v=np.linspace(0,1,N);d,K,p,h,n=D(v,q,.9);c=n*np.exp(-2*0);pv=np.gradient(p,v,edge_order=2);w=4*n*n;y=w*pv;dl=np.r_[0,np.cumsum((y[1:]+y[:-1])/2*np.diff(v))];Kf=lambda e:resp(v,(h+e*hof(v,dl))[None],0*h[None],np.array([N-1]),np.array([N-1]))[1][0];e=2e-3
        def fin(ep):
            nn=np.arctanh(ep*n)/2;L=np.r_[0,np.cumsum(np.sqrt(((nn[1:]-nn[:-1])/np.where(p[1:]==p[:-1],1,p[1:]-p[:-1]))**2+np.cosh(nn[1:]+nn[:-1])**2)*(p[1:]-p[:-1]))];return nf.cls(v,[np.gradient(L,v,edge_order=2)])[1][-1]
        k0=fin(0.);print(N,'K %.5f'%K,'respk (n=eps e^{-2phi}/2...): D[n]=%.5f'%d,'DK[delta]=%.5f'%((Kf(e)-Kf(-e))/2/e),'finite: [K(eps)-K(0)]/(eps/2)^2 =',[round((fin(ep)-k0)/(ep/2)**2,5) for ep in (.05,.1,.2)],'phi range',np.ptp(p))
