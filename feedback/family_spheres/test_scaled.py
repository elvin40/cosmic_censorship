"""Cross-check of sph.cpp (polar, scaled) against gen.py (Cartesian) and hom.py; charts 1 and 2 against each other."""
from lib import *; from midell import *; from hom import setup, Hom
rng=np.random.default_rng(1)
for e,k in [(1.3,.6),(.3,.9),(4,.3),(2,.95)]:
    for mid in (0,1):
        q=np.sqrt(1-k*k) if mid else k; v=info(1,e,q,mid); c,A0,C0=setup(e,k); A=Aex(e,c,k*k) if mid else A0; assert abs(v[0]-c)<1e-12
        C,HD=HDof(e,c,A); Q=Qell(C); w=v[4]; yell=Yell(C)/w**2; h4,h2,sg=rng.normal(size=3); sg=abs(sg); g=rng.normal(size=4)*.1; io=rng.normal(size=2)*.1
        # gamma: c2,s2,c4,s4 -> monomials
        G=g[0]*np.array([1,0,0,0,-1.])+g[1]*np.array([0,2,0,2,0.])+g[2]*np.array([1,0,-6,0,1.])+g[3]*np.array([0,4,0,-4,0.])
        H2=h2*np.array([Q[0,0],2*Q[0,1],Q[1,1]])/w+np.array([io[0],2*io[1],-io[0]])
        R=rng.uniform(size=6); ph=rng.uniform(0,3,size=6)
        # raw values from gen (undo normalisation)
        import gen
        src=ErQ(e,c,A,H2,sg,h4*yell+G,np.arcsin(np.sqrt(R)),ph); o=fG(1,e,q,mid,np.r_[sg,h4,g],2,np.r_[h2,io],R,ph)
        s=(2*o[:,4]/2/1 if 0 else np.abs(o[:,4])+o[:,5]); print(e,k,mid,'X',np.abs(o[:,6]-src[3]).max(),'Delta',np.abs(o[:,3]-src[2]).max(),'Er',np.abs(o[:,0]/s-src[0]).max(),'Q',np.abs(o[:,1]/(o[:,3]*s**2)/src[1]-1).max(),end=' ')
        # chart 2: d=1/e, scaled sig same (X multiplied by d): H scaled by d, so h4->h4*d, gamma: H=..+d^2 g/d => g->g/d
        d=1/e; o2=fG(2,d,q,mid,np.r_[sg,h4*d,g/d],2,np.r_[h2*d,io/d],R,ph); s2=np.abs(o2[:,4])+o2[:,5]; print('chart2',np.abs(o2[:,0]/s2-o[:,0]/s).max(),np.abs(o2[:,1]/s2**2/(o[:,1]/s**2)-1).max())
    h=Hom(e,k); p=np.exp(.3*np.cos(2*np.arange(64)*2*np.pi/64)); 
    C,HD=HDof(e,*setup(e,k)[:2]); w=info(1,e,k,0)[4]; from hom import cs,sn,ph as PH; mon=np.stack([cs**4,cs**3*sn,cs**2*sn**2,cs*sn**3,sn**4],1); pY=h.tr_(mon@Yell(C)/w**2,4); g0,g1,g2,_=h.G(pY); t=.37
    o=fN(1,e,k,0,1,1.,np.zeros(6),np.r_[1,t,0,0,0,0],2,PH); F=(g0+g1*t+g2*t*t)*t*pY*pY; print('   N-condition vs hom.G',np.abs(o[:,1]/F-1).max())
