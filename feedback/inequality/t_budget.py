"""Is C=1 on the cone a property of the solution? Same budget as ../budget.py (fixed u and r) with the weight |eta|^p; any p must give the same sum."""
import sys; sys.argv=[sys.argv[0],sys.argv[1],'1e-9']; sys.path.insert(0,'..')
from budget import *
if __name__=='__main__':
    z=np.load(f'../crit_run_{tag}.npz');U,H=z['u'],z['H'];ps=float(np.load(f'../crit_{tag}.npz')['a'])
    pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
    v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0]);rho=np.exp(-Dl/2);us=ex[6]+(ex[6]-ex[5])*rho/(1-rho)
    t,mu,ze,ph=np.array(json.load(open(f'../cone_{tag}.json'))['1.0']);T=np.linspace(-np.log(us-1.0),-np.log(us-ex[6]),1500)
    with Pool(2) as P: Sm,Sp=P.map(run,[ps-dp,ps+dp])
    Tk=np.arange(2.0,min(T[-1],6.2),0.004);R=[]
    for tk in Tk:
        u=us-np.exp(-tk);r=np.exp(-np.interp(tk,T,t));a=prof(Sp,u,r);b=prof(Sm,u,r);d=(a-b)/(2*dp);h,phi,gg,gb,hp=(a+b)/2;tau=us-u;eta,etab,dg,dgb,_=d
        R.append((eta,(gg-gb)*(eta-etab)/(2*r)*tau,(dg-dgb)*(h-phi)/(2*r)*tau,dgb/2*hp*tau))
    R=np.array(R)*np.exp(-LAM*Tk)[:,None]
    for T0 in (2.3,3.16,4.02):
        m=(Tk>=T0)&(Tk<T0+Dl/2); y=R[m]; s=y[:,0]/abs(y[:,0]).max()
        for p in (1.2,1.5,2,3,6):
            W=np.abs(s)**(p-1)*np.sign(s); n=np.trapezoid(W*y[:,0],Tk[m]); q=[np.trapezoid(W*y[:,k],Tk[m])/n for k in (1,2,3)]
            print('window %.2f p=%.1f A %.3f B %.3f C %.3f sum %.3f'%(T0,p,*q,sum(q)))
