"""Regular self-similar solutions with plateau at infinity, in X=x/rho_c, x normalized so that B/x -> 1: h = s t + F(X), rho_c ~ e^{g t}, s=1+g, k=(1+g)/(1-g).
sigma=X F': sigma (W-1+g) = s - a W theta, theta_y=sigma-theta, log(1+a)_y=theta^2-a, log(beta)_y=a, W=beta/X, y=log X; beta(0)=1-g (definition of rho_c)."""
import numpy as np; from scipy.integrate import solve_ivp; from functools import lru_cache
Y0,Y1=-9.,70.
@lru_cache(None)
def prof(g):
    s=1+g
    def f(y,u):
        th,la,lb=u; a=np.expm1(la); W=np.exp(lb-y); sg=(s-a*W*th)/(W-1+g); return [sg-th,th*th-a,a]
    X=np.exp(Y0); c=s/(1-g)**1   # F'(0)=s/beta0
    th=c*X/2; a=th*th/3; u=[th,a,np.log(1-g)+a/2]
    r=solve_ivp(f,(Y0,Y1),u,method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True); assert r.success; return r.sol
def fields(g,y):
    y=np.asarray(y,float); q=prof(round(float(g),12))(np.clip(y,Y0,Y1)); lo=y<Y0; th,la,lb=q; th=np.where(lo,th*np.exp(y-Y0),th); la=np.where(lo,la*np.exp(2*(y-Y0)),la); a=np.expm1(la); W=np.exp(lb-np.where(lo,y,np.clip(y,Y0,Y1))); sg=(1+g-a*W*th)/(W-1+g); return th,a,W,sg
if __name__=='__main__':
    y=np.array([-1,0,.5,1,1.5,2,3,5,8,12.])
    for g in (.1,.14,.2,.3,.4,.5,.6):
        th,a,W,sg=fields(g,y); print('g %.2f k %.2f'%(g,(1+g)/(1-g)),'theta',np.round(th,4),'W',np.round(W,4))
