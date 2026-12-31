"""Check of 5.2: P(y)^2 <= 1/(1/q^2-sigma g(1-r1^2)) and K<=k0 for random h with max|h'|=q=0.85 (reference code)."""
import sys;sys.path[:0]=['../refcode']
import numpy as np,ref
q=.85;gh=np.exp(q*q/8);sg=1/6+1/(12*np.sqrt(3));rng=np.random.default_rng(0);v,vp=ref.lin(1.,401);w=[];ks=[]
for t in range(40):
    x=v;c=rng.normal(size=9);hp=np.tanh(3*sum(a*np.cos(np.pi*k*x) for k,a in enumerate(c)));hp=hp*q/abs(hp).max();h=np.r_[0,np.cumsum((hp[1:]+hp[:-1])/2*vp[0])]
    X,k=ref.first(vp,h[None]);E=ref.go(v,vp,h[None],store=2);A=E[0];K=ref.Klog(E[1],vp[::2])[0];ks.append(K.max())
    # h on later cones from the field: evolve with red's rhs
    import red
    H=h.copy();KK=np.zeros(401);z=np.zeros(401)
    for i in range(380):
        d1=np.zeros((5,401));d2=np.zeros((5,401));p=np.zeros((3,401));dl=vp[0]
        red.rhs(v,H,KK,z,z,z,z[:0],i,401,*d1,p);red.rhs(v,H+dl*d1[0],KK+dl*d1[1],z,z,z,z[:0],i+1,401,*d2,p);H=H+dl*(d1[0]+d2[0])/2;KK=KK+dl*(d1[1]+d2[1])/2
        lam=np.exp(-KK[i+1:]);r=np.r_[0,np.cumsum((lam[1:]+lam[:-1])/2*dl)];P=abs(np.diff(H[i+1:])/np.diff(r)).max();w.append(P**2*(1/q**2-sg*gh*(1-r[-1]**2)))
print('max P^2/bound',max(w),'max K',max(ks),'bound k0 0.03511')
