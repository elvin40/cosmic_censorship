"""Dispersing data for which K(y,V), y small, is not convex. phi0 = X*(1/2)log((r^2+d^2)/(r^2+rho^2)) + Y*r^2-type pulse at 1; h0=(r phi0)'. All rays up to V=1.3 reach the center.
Second derivatives of K(y,V), r(y,V), sqrt(V-y-r), K(V,V) along the worst direction for K_y(0,V)."""
from beyond import *
def data(v,d,rho,w=.05):
    p1=.5*np.log((v*v+d*d)/(v*v+rho*rho));q1=v*v*(1/(v*v+d*d)-1/(v*v+rho*rho));return p1+q1,G(v,1.,w)
def grid(d,q): return np.r_[0,np.geomspace(d/30,.7,int(q*np.log(21/d))),np.linspace(.7,1.3,6*q+1)[1:]]
if __name__=='__main__':
    for d,rho,X,q in [(a,b,c,q) for a,b,c in ((1e-6,.005,.3),(1e-8,.005,.3),(1e-8,.005,.25),(1e-8,.005,.35)) for q in (20,40)]:
        v=grid(d,q);h1,h2=data(v,d,rho);B=quants(v,.05*h2);Y=.05*np.sqrt(.05/B['L'][0,-1]);c=dn.run(v,X*h1+Y*h2)[0]
        ys=[0]+[int(np.searchsorted(v,z)) for z in (d,30*d,1e-3,.1)];e=(.03*X,.03*Y)
        def F(a,b):
            Q=quants(v,(X+a*e[0])*h1+(Y+b*e[1])*h2);z=lambda n,f=lambda t:t:[f(Q[n][i,-1]) for i in ys];r=-np.array(z('-r'));return np.array([[Q['K_y'][0,-1]]+z('K')[1:]+[Q['K'][-1,-1]],[-np.exp(-Q['K'][-1,-1])]+list(-r[1:])+[0],[0]+[np.sqrt(v[-1]-v[i]-r[k]) for k,i in list(enumerate(ys))[1:]]+[0],[Q['K+L'][i,-1] for i in ys]+[0],[Q['K-log om'][i,-1] for i in ys]+[0]]),Q
        O={(a,b):F(a,b) for a in(-1,0,1) for b in(-1,0,1)};T=lambda a,b:O[a,b][0];H11=T(1,0)+T(-1,0)-2*T(0,0);H22=T(0,1)+T(0,-1)-2*T(0,0);H12=(T(1,1)-T(1,-1)-T(-1,1)+T(-1,-1))/4
        def lo(i,j): w=np.linalg.eigvalsh([[H11[i,j],H12[i,j]],[H12[i,j],H22[i,j]]]);return w[0]/max(abs(w))
        Q=O[0,0][1];print('d %g X %g N %d codes (all corners) %s L0 %.3f max mu %.3f K(V,V) %.3f || smallest eig/max: K_y(0,V) %.4f; K(y,V) at y=d,30d,1e-3,.1: %.4f %.4f %.4f %.4f; K(V,V) %.4f; -lam(V,V) %.4f | -r: %.4f %.4f %.4f %.4f | sqrt(V-y-r): %.4f %.4f %.4f %.4f | K+L: %.4f %.4f %.4f | K-log om %.4f %.4f %.4f'%(d,X,len(v),[dn.run(v,(X+a*e[0])*h1+(Y+b*e[1])*h2)[0] for a in(-1,1) for b in (-1,1)],Q['L'][0].max(),1-np.exp(-np.nanmax(Q['-log om'])),Q['K'][-1,-1],*[lo(0,j) for j in range(6)],lo(1,0),*[lo(1,j) for j in (1,2,3,4)],*[lo(2,j) for j in (1,2,3,4)],*[lo(3,j) for j in (0,2,3)],*[lo(4,j) for j in (0,2,3)]),flush=True)
