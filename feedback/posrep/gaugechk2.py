"""Independent check of c3<0 at fixed central proper time u: nonlinear runs at several sigma, w(u,v;sigma) by interpolation, polynomial fit in sigma. Datum: stored minimizer cos."""
from taylor import *
from scipy.interpolate import CubicSpline as CS
gr,f=data()['stored minimizer cos'];sg=np.linspace(.05,1.,20)
for N in (481,961):
    v,vp=gr(N);h=f(v)-f(v)[0]
    if N==481: s=thr(v,vp,h)
    y=v[::2];w=[]
    for q in sg:
        A,*_=go(v,vp,np.sqrt(q)*s*h,store=1,jump=1e9);K=-np.log1p(A[:,0,0]/vp);C=np.exp(-np.array([K[i,2*i] for i in range(len(y))]));u=CS(y,C).antiderivative()(y);o=[]
        for V in (.75,):
            j=int(np.argmin(abs(v-V)));j-=j%2;m=j//2+1;o.append(CS(u[:m],-np.expm1(-K[:m,j]))(np.array([.6833333])))
        w.append(o)
    w=np.array(w);F=w/sg[:,None,None];c=np.polynomial.polynomial.polyfit(sg,F.reshape(20,-1),9).reshape(10,1,1)
    print(N,'direct fit c1..c4 at u=.68333, v=.75:',c[:4,0,0],'series: c3=-2.09e-7 (c1 .0038454, c2 7.7166e-5)',flush=True)
