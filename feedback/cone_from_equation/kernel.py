"""Sign of the memory kernel k(x,w) of the equation of p=d_x(delta h) at fixed central time and fixed radius:
 D p=(2aB/x-1)p+(B/x^2) int_0^x k(x,w)p(w)dw,  k=(w/x)3[(1+a)theta^2-a]+(1+a)(2 sigma-3 theta+theta^3) m_w(x)+Q M_w(x),
 m_w(x)=(w/(xB(x))) int_w^x 2 theta B ds/s,  M_w(x)=int_w^x (1+a) m_w dy/y,  Q=(x^2/B) V_x.
Self-similar solutions (parameter K): ODE from the center. usage: kernel.py"""
import numpy as np; from scipy.integrate import solve_ivp, cumulative_trapezoid as ct
def selfsim(K,n=4001):
    """h_t=c constant, c^2=K; X=r/(B(0) unit); past cone at B=X. returns fields on x in (0,1]"""
    c=np.sqrt(K); g=c; e=1e-4                       # near 0 (B(0)=1): h_x=c, theta=gx/2, a=g^2x^2/12
    def F(l,y):
        x=np.exp(l); th,a,lB=y; B=np.exp(lB); hx=(c-a*B*th/x)/(B-x); return [x*hx-th,(1+a)*(th*th-a),a]
    ev=lambda l,y:np.exp(y[2]-l)-1-1e-7; ev.terminal=True
    s=solve_ivp(F,(np.log(e),5.),[g*e/2+0*e,g*g*e*e/12,g*g*e*e/24],method='DOP853',rtol=1e-12,atol=1e-14,events=ev,dense_output=True); l1=s.t[-1]; l=np.linspace(np.log(e),l1,n); th,a,lB=s.sol(l); B=np.exp(lB); X=np.exp(l); hx=(c-a*B*th/X)/(B-X); hx[-3:]=np.interp(X[-3:],X[-40:-10],hx[-40:-10]) if 0 else hx[-3:]
    return X/X[-1],th,a,B/B[-1],X*hx
def kern(x,th,a,B,sg):
    """matrix k(x_i,x_j) x_i/x_j (j<=i) in units of theta(x_i)^2 max..., and the three coefficients"""
    l=np.log(x); V=B/x*(sg+a*th); Q=x/B*np.gradient(V,l,edge_order=2); c1=3*((1+a)*th**2-a); c2=(1+a)*(2*sg-3*th+th**3); I=np.r_[0,ct(2*th*B,l)]; n=len(x); m=(I[:,None]-I[None])/B[:,None]          # x m_w/w
    G=(1+a)/(x*B); P1=np.r_[0,ct(G*I,l)]; P0=np.r_[0,ct(G,l)]; M=((P1[:,None]-P1[None])-I[None]*(P0[:,None]-P0[None]))*x[:,None]  # x M_w/w
    k=c1[:,None]+c2[:,None]*m+Q[:,None]*M; k[np.triu_indices(n,1)]=np.nan; return k,c1,c2,Q,V
if __name__=='__main__':
    for K in (1/3,.4,.5,.55,.5761319757,.62,.6968848):
        x,th,a,B,sg=selfsim(K); j=np.unique(np.r_[np.arange(0,len(x)-1,8)]); X=[f[j] for f in (x,th,a,B,sg)]; k,c1,c2,Q,V=kern(*X); r=k/X[1][:,None]**2; i=np.nanargmin(r.ravel()); u,v=np.unravel_index(i,r.shape); W=X[4]; Wx=np.gradient(W,X[0])
        print('K %.4f a_C %.4f (=K) theta_C %.4f | min k*(x/w)/theta^2 = %+.4f at x %.3f w %.3f | min c1/theta^2 %.3f c2/theta %.3f | V_x>0 on x<%.3f, min V_x/max %.3f'%(K,a[-1],th[-1],r[u,v],X[0][u],X[0][v],(c1/X[1]**2).min(),(c2/X[1]).min(),X[0][np.argmax(np.r_[Wx<0,True])] if (Wx<0).any() else 1,Wx.min()/Wx.max()))
