"""First-cone limit of (V): v*(V)/y = f_v(rho)-H_X (SQRTS.md 4.3), smooth data of data.py. Optimizes the shape."""
from data import *;from scipy.optimize import minimize
def val(x,B,db,eps,A,c,sig,N=6001,full=False):
    """direction: d x = x, d B = db*B. returns relative value at every v"""
    v,vp=grid(N,eps,c,sig,.5);a,b,_,_=th(v,eps,A,c,sig);T=x*a+B*b;D=x*a+db*B*b;q=np.r_[0,vp[1:]/v[1:]]
    cu=lambda f:np.r_[0,np.cumsum((f[1:]+f[:-1])/2)]
    L=[cu(z*q) for z in (T*T,2*T*D,2*D*D)];E=np.exp(L[0]);Y=[np.expm1(L[0]),E*L[1],E*(L[2]+L[1]**2)];X=[cu(z*vp)[1:]/v[1:] for z in Y];l=[z*q for z in (T*T,2*T*D,2*D*D)]
    dY=[E*l[0],E*(l[1]+L[1]*l[0]),E*(l[2]+2*L[1]*l[1]+(L[2]+L[1]**2)*l[0])];w=[cu(v*z)[1:]/v[1:] for z in dY];r=X[1]/X[0]   # Y-mean Y = (1/v) int r dY, no cancellation
    s=(w[2]-r*w[1]+r*r*w[0]/2)/(abs(w[2])+abs(r*w[1])+r*r*w[0]/2)
    return (v[1:],s,L[0]) if full else s[v[1:]>1.2*c].min()
sg=lambda t:1/(1+np.exp(-t))
def par(z,x,al,c=.05): return dict(x=x,B=.6*sg(z[0]),db=-40*sg(z[1]),eps=1e-3*np.exp(-al/x**2),A=c*np.exp(-1-6*sg(z[2])),c=c,sig=c*(.08+.4*sg(z[3])))
if __name__=='__main__':
    for x,al in ((.5,16),(.5,20),(.6,25),(.6,40)):
        f=lambda z:val(**par(z,x,al),N=1501)
        r=minimize(f,[-.3,-.3,0.,-1.],method='Nelder-Mead',options=dict(maxiter=250));p=par(r.x,x,al);v,s,L=val(**p,full=True);k=s[v>.06].argmin();print({k:float('%.4g'%t) for k,t in p.items()},'min rel',s[v>.06].min(),'at v',v[v>.06][k],'L0',L[-1],flush=True)
