"""Referee code for F(sigma)=(q+sigma)*det(amplitudes); equations typed from THEOREM A.2.2, own integration with t^{-sigma/q} removed."""
import numpy as np
from scipy.integrate import solve_ivp
def run(K,sig,te=1e-6,x0=1e-5,full=False):
    k=np.sqrt(K);q=1-K;ka=K/q;a=sig/q
    def f(l,Y):   # l=-log t, d/dl=-theta
        rho,H,Ph,I0,lnA=Y[:5];y=Y[5:].reshape(5,2);r,r1,W,W1,m=y
        P=k+q*rho*H;g=P*P/(1-q*rho)+q*H*H*rho;Q=1-q*rho
        X=rho*((Q*g*(2+g)+sig*g)*r-2*Q*(1+g)**2*m)+g*(2*q*rho-1)*r1;v=-g*rho*Q
        th=np.array([r1,(X-sig*r1)/q,W1,(Ph*X-k*r1+v*(W-Ph*r)-sig*W1)/q,
          (H*(Ph*rho*r-Ph*r1-rho*W+W1)-H*H*r1/2)/(1+g)+H*H*rho*(g*r/2/(1+g)-m)])
        return -np.r_[rho-rho*rho*(1+2*k*H+H*H),ka*(H-1/k)+rho*H*(H*H+2*k*H-1),rho*H,-(rho+rho*0) ,-g*Q/q,(th+a*y).ravel()]
    x=x0;l0=-np.log(1-x)
    y0=np.array([[x,0],[-1,0],[0,x],[0,-1],[0,0.]])*(1-x)**a
    b0=[-(1/x-(2-K)/(2*q)),(ka*x/2+K*(4-3*K)/(12*q*q)*x*x)/k,0,0,0]
    s=solve_ivp(f,[l0,-np.log(te)],np.r_[b0,y0.ravel()],method='LSODA',rtol=1e-12,atol=1e-17)
    Y=s.y[:,-1];rho,H,Ph,_,lnA=Y[:5];r,r1,W,W1,m=Y[5:].reshape(5,2)
    P0=Ph-rho*H;W=W-P0*r;W1=W1-P0*r1       # Phi(cone)=0
    J=K*(2+K+sig)*r-2*(1+K)**2*m;Kc=-K*W-J/k
    B1=(1+sig)*r1-rho*J if sig>-K else None
    G=(K*(2+K+sig)*r+2*k*(1+K)*W)/(K-sig) if abs(sig-K)>1e-9 else None
    beta=(r1-rho*J/(1+sig) if sig>-.5 else r1+rho*G)*te**ka   # E already divided out: t^{-e1}=t^{ka} t^{a}
    betaG=(r1+rho*G)*te**ka if G is not None else None
    gt=(q+sig)*(W1-r1/k)-rho*Kc
    lam=-rho/te;c=(1/k-H)*lam/(1+ka)*te**(-ka)
    c=((1/k-H)-(1/K+1)/k*K/k**0*0)*lam/(1+ka)*te**(-ka)
    # scale: columns have r=x at center while S has R(0)=1; a=R'(center)
    return dict(F=beta[0]*gt[1]-beta[1]*gt[0],beta=beta,betaG=betaG,gt=gt,Ainf=np.exp(lnA)*te**ka,lam=lam,c=c)
def slope_a(K,te=1e-7):
    k=np.sqrt(K);q=1-K;ka=K/q   # ln R: theta lnR = rho ; R=a x at center
    f=lambda l,Y:-np.array([Y[0]-Y[0]**2*(1+2*k*Y[1]+Y[1]**2),ka*(Y[1]-1/k)+Y[0]*Y[1]*(Y[1]**2+2*k*Y[1]-1),Y[0]])
    x=1e-5;s=solve_ivp(f,[-np.log(1-x),-np.log(te)],[-(1/x-(2-K)/(2*q)),(ka*x/2)/k,np.log(x)],method='LSODA',rtol=1e-12,atol=1e-16)
    rho,H,lR=s.y[:,-1];s1=(1/K+1)/(1-ka)
    lam=-rho/te;return np.exp(-lR),lam,((1-k*H)-s1*(-rho))/k*lam/(1+ka)*te**(-ka)
if __name__=='__main__':
    import csv
    sc={round(float(r['k2']),4):float(r['sigma_star']) for r in csv.DictReader(open('<repo>/k_selfsimilar/scan.csv'))}
    from scipy.optimize import brentq
    for K in (.01,.03,.1,.2,.3,.33):
        k=np.sqrt(K);q=1-K;ka=K/q;a,lam,c=slope_a(K)
        F1=run(K,-1.)['F'];form=-K*(1+ka)*2*k*lam*c/a**2
        g=run(K,-K);formK=-g['beta'][1]*(1-2*K)*(1+ka)*c/a
        root=brentq(lambda s:run(K,s)['F'],-1+1.5*K,-1+2.6*K,xtol=1e-9)
        print(f'K={K}: F(-1)={F1:.6g} formula {form:.6g} | F(-K)={g["F"]:.6g} formula {formK:.6g} beta2(-K)={g["beta"][1]:.4g} | F(-q)={run(K,-q)["F"]:.5g} | root {root:.8f} scan {sc[K]:.8f}')
        for s0 in (-q,-K,0.,K,-.5):
            v=[run(K,s0+d)['F'] for d in (-1e-4,0,1e-4)];print(f'   sigma0={s0:.3f} second difference/F: {(v[0]-2*v[1]+v[2])/v[1]:.1e}, slope {(v[2]-v[0])/2e-4:.4g}')
        S=np.r_[np.linspace(-1,1,81),np.geomspace(1.1,2000,40)];v=[run(K,s)['F'] for s in S];ch=np.nonzero(np.diff(np.sign(v)))[0]
        print('   sign changes:',[(round(S[i],4),round(S[i+1],4)) for i in ch],flush=True)
        for s in (10,100,1000,5000):
            d=run(K,s);D=d['F']/(q+s);print(f'   s={s} D={D:.6f} Ainf={d["Ainf"]:.6f} (D-A)*s/log s={(D-d["Ainf"])*s/np.log(s):.4f} beta2*s/log s={d["beta"][1]*s/np.log(s):.4f} gamma2={d["gt"][1]/(q+s):.5f}')
