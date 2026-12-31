"""Simple explicit profiles h(x) on [0,1]: pulse near the center. Two codes: core.py (gamma grid) and an independent direct quadrature on [0,1] in h (own, from (2.1), B = mean of e^A on [0,x] over mean on [0,1], and (3.3) definition k(1-G)+DG[X])."""
import numpy as np,sys
def direct(hf,hxf,n=6001,lo=1e-7,full=False,sc=None):
    """direct: grid refined at both ends. X=(B-x)h_x+B theta; DK2, DS by exact first variation of P0(u)."""
    s=np.linspace(0,1,n);x=np.unique(np.r_[0,np.geomspace(lo,.5,n),1-np.geomspace(lo,.5,n),1])
    h=hf(x);hx=hxf(x)
    # cumulative with Simpson using midpoints
    m=(x[1:]+x[:-1])/2;dx=np.diff(x);hm=hf(m)
    cs=lambda f,fm:np.r_[0,np.cumsum(dx*(f[:-1]+4*fm+f[1:])/6)]
    H=cs(h,hm);ph=np.where(x>0,H/np.where(x>0,x,1),h[0]);phm=(H[:-1]+dx*(5*h[:-1]+8*hm-h[1:])/24)/m;th=h-ph;thm=hm-phm
    xs=np.where(x>0,x,1);f=np.where(x>0,th**2/xs,0);A=cs(f,thm**2/m);fm=thm**2/m;Am=A[:-1]+dx*(5*f[:-1]+8*fm-f[1:])/24
    g=np.exp(A-A[-1]);gm=np.exp(Am-A[-1]);gb=cs(g,gm);q=cs(g*th**2,gm*thm**2);Bx=np.where(x>0,q/xs**2,0)/gb[-1];B=np.where(x>0,gb/xs,g[0])/gb[-1];k=q[-1]/gb[-1]
    X=(B-x)*hx+Bx*th
    # inner products on [u,1]
    tl=lambda f:np.r_[np.cumsum((dx*(f[1:]+f[:-1])/2)[::-1])[::-1],0]
    r=1-x;r[-1]=1;h0=h-h[-1];m1=tl(h0)/r;P=tl(h0*h0)-m1**2*r;mX=tl(X)/r;DP=2*(tl(h0*X)-m1*mX*r);P[-1]=DP[-1]=0
    T=np.trapezoid;K2=T(P/r**2,x);DK=T(DP/r**2,x);S=.5*T(P**2/r**2,x);DS=T(P*DP/r**2,x);G=K2+S
    return dict(k=k,K2=K2,S=S,G=G,lhs=k*(1-G)+DK+DS,I0=k+DK,A=A[-1],ratio=(k*(1-G)+DK+DS)/(k*G))
if __name__=='__main__':
    import jax.numpy as jnp;from core import summary
    for w in (.03,.1,.2,.3):
        for a in (1,2,4,6,10,20):
            hf=lambda x:a*np.exp(-(x/w)**2);hx=lambda x:-2*x/w**2*hf(x)
            r=direct(hf,hx,3001);r2=direct(hf,hx,9001);print('gauss',w,a,'lhs/k %.5g %.5g G %.4g K2 %.4g A %.4g ratio %.4g'%(r['lhs']/r['k'],r2['lhs']/r2['k'],r['G'],r['K2'],r['A'],r['ratio']))
