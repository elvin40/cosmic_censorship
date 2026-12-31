"""First-cone violation with a general slow profile: theta, chi as functions of log r. Core: theta = x r^2/(r^2+eps^2), chi=theta. Outer 9 e-folds: PCHIP through free knots, |theta|<=m. Objective: rel at v=1 on the first cone."""
from data import *;from scipy.optimize import minimize;from scipy.interpolate import PchipInterpolator
LK=np.r_[np.linspace(-9,-5,5),np.linspace(-4.5,0,16)]
def thch(z,v,x,eps,m):
    n=len(LK)-1;t=np.r_[x,m*np.tanh(z[:n])];c=np.r_[x,z[n:]];l=np.log(np.maximum(v,1e-300));core=v*v/(v*v+eps*eps);o=l>LK[0]
    a=x*core;b=a.copy();a[o]=PchipInterpolator(LK,t)(np.minimum(l[o],0));b[o]=PchipInterpolator(LK,c)(np.minimum(l[o],0));return a,b
def grid2(N,eps,f=.55):
    """f of the rays uniform in log r over [e^-9,1], rest over the scales down to eps"""
    s=9.;F=lambda v:(1-f)*np.arcsinh(v/eps)/np.arcsinh(1/eps)+f*np.log1p(v*np.exp(s))/np.log1p(np.exp(s))
    x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.ones(N)
    for _ in range(250): m=(lo+hi)/2;q=F(m)<x;lo=np.where(q,m,lo);hi=np.where(q,hi,m)
    v=hi;v[0]=0;v[-1]=1;return v,1/((1-f)/np.arcsinh(1/eps)/np.hypot(v,eps)+f/np.log1p(np.exp(s))/(v+np.exp(-s)))/(N-1)
def firstrel(T,D,v,vp,full=False):
    q=np.r_[0,vp[1:]/v[1:]];cu=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2)]
    l=[z*q for z in (T*T,2*T*D,2*D*D)];L=[cu(z) for z in l];E=np.exp(L[0]-L[0][-1]);Y=[E-np.exp(-L[0][-1]),E*L[1],E*(L[2]+L[1]**2)]
    X=[cu(z*vp)[1:]/v[1:] for z in Y];dY=[E*l[0],E*(l[1]+L[1]*l[0]),E*(l[2]+2*L[1]*l[1]+(L[2]+L[1]**2)*l[0])];w=[cu(v*z)[1:]/v[1:] for z in dY];r=X[1]/X[0]
    s=(w[2]-r*w[1]+r*r*w[0]/2)/(abs(w[2])+abs(r*w[1])+r*r*w[0]/2);return (s,L[0]) if full else s[-1]
if __name__=='__main__':
    import json;out=[]
    for x,al,m in ((.7,25,.8),(.7,40,.8),(.8,60,.8),(.6,25,.6)):
        eps=np.exp(-9-al/x**2);v,vp=grid2(1201,eps);n=len(LK)-1;l=LK[1:]
        th0=np.where(l<-3.4,x,np.where(l<-2.6,.95*m,.02));ch0=np.where(l<-3.4,x,np.where(l<-2.6,-10*m,0.))
        f=lambda z:firstrel(*thch(z,v,x,eps,m),v,vp);r=minimize(f,np.r_[np.arctanh(np.minimum(th0/m,.98)),ch0],method='L-BFGS-B',options=dict(maxiter=60,maxfun=6000))
        s,L=firstrel(*thch(r.x,v,x,eps,m),v,vp,True);print(x,al,m,'rel',r.fun,'L0',L[-1],'theta',np.round(m*np.tanh(r.x[:n]),2),'chi',np.round(r.x[n:],1),flush=True);out.append(dict(x=x,al=al,m=m,eps=eps,z=list(r.x),rel=r.fun))
        json.dump(out,open('prof.json','w'))
