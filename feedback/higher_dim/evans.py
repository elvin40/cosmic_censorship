"""n=2 (S^2xS^2): coefficient A(lam;cT) of the rough branch p^(2-2lam) of the center-regular perturbation at the cone; every cT<1/6 (An-Zhang), smooth or not.
Growing mode in the regularity class of the background (p^2 log p) <=> A=0, lam>0. p=1-2x/gt."""
import numpy as np, sys
from scipy.integrate import solve_ivp
k=np.sqrt(.5)
def rhs(t,Y,lam):
    x,psi,q,lg,gt,c,P,L,G=Y; g=np.exp(lg); V=-np.exp(2*psi/k); h=gt-2*x; a=2/k
    gtp=((1-2*x*x*V)*g-gt)/x; hq2=(2*k+4*x*q-2*gt*q-x*gtp*q+x*g*a*V)            # x h psi''
    Gp=((1-2*x*x*V)*g*L-2*x*x*g*a*V*c-G)/x
    hP2=2*lam*(c+x*P)+4*x*P-2*G*q-2*gt*P-x*(Gp*q+gtp*P)-G*hq2/h+x*g*a*V*(L+a*c)   # x h chi''
    m=x*h/gt
    return [m,m*q,hq2/gt,m*x*q*q,m*gtp,m*P,hP2/gt,m*2*x*q*P,m*Gp]
def stop(t,Y,lam): return (1-2*Y[0]/Y[4]).real-1e-4
stop.terminal=True
def A(cT,lam,T=70,full=False):
    lam=complex(lam); S=1/np.sqrt(1+abs(cT)); x=1e-4*S; p0=k/2*np.log((k*k-3*cT)/2)
    V0=-(k*k-3*cT)/2; a=2/k
    # psi=p0+k x+b x^2, chi=1+lam x+c2 x^2: from the equation at order x^0 (coefficient of x)
    b=(cT/k+k)/2
    # chi2: order x: x h chi''-> 2 c2 ; solve by residual (linear)
    c2=0j
    f=lambda c2:(lambda Y:(rhs(0,Y,lam)[6]*Y[4]-x*(Y[4]-2*x)*2*c2)/x)([x,p0+k*x+b*x*x,k+2*b*x,k*k*x*x/2,1+cT_g(cT,x),1+lam*x+c2*x*x,lam+2*c2*x,k*lam*x*x,-2/3*a*V0*x*x+k*lam*x*x/3])
    f0,f1=f(0j),f(1+0j); c2=-f0/(f1-f0)
    Y=[x,p0+k*x+b*x*x,k+2*b*x,k*k*x*x/2,1+cT_g(cT,x),1+lam*x+c2*x*x,lam+2*c2*x,k*lam*x*x,-2/3*a*V0*x*x+k*lam*x*x/3]
    r=solve_ivp(rhs,[0,T],np.array(Y,complex),args=(lam,),rtol=1e-10,atol=1e-12,method='DOP853',dense_output=True,events=stop)
    te=np.linspace(0,r.t[-1],1500); Z=r.sol(te); p=(1-2*Z[0]/Z[4]).real
    m=(p<1e-2)&(p>1.01e-4); p=p[m]; c=Z[5][m]; P=(Z[6]*Z[0])[m]; mu=2-2*lam; l=np.log(p)
    # fit chi and chi' with p^mu*{1,p,pl,p^2,p^2l,p^2l^2}+{1,p,pl,p^2,p^2l,p^2l^2}
    B=[(i,j) for i in range(4) for j in range(i+1)]
    if min(abs(mu-i) for i in (1,2))<1e-9: return np.nan
    M=np.array([p**i*l**j for i,j in B]+[p**(mu+i)*l**j for i,j in B]).T
    s=np.sqrt((abs(M)**2).sum(0)); w=np.ones(len(p))
    co,*_=np.linalg.lstsq(M/s,c,rcond=1e-14); co=co/s; fit=abs(M@co-c).max()/abs(c).max()
    return (co[len(B)],fit,co) if full else co[len(B)]
def cT_g(cT,x):   # gt = y g, y=1-cT x^2-2cT x^3, g=1+k^2 x^2/2+(2/3)k*2b x^3
    b=(cT/k+k)/2; return (1-cT*x*x-2*cT*x**3)*(1+k*k*x*x/2+4/3*k*b*x**3)-1
if __name__=='__main__':
    print('controls: smooth member 0, expected zeros 1.5; member 1: 1.5, 4.74829')
    for cT,L in ((-.2176353313,(1.4,1.49,1.5,1.51,1.6,2.5)),(-12.78852672,(1.4,1.5,1.6,4.7,4.748,4.8,5.5))):
        for l in L: a,f,_=A(cT,l,full=True); print(cT,l,a,'fit',f)
