"""Exact one-cone formula in the variable d (a=1): state gamma(t) on t>=0, piecewise linear in a grid of t.
G=int F(e)dx, F=e+mu e^2/2. Returns I (direct formula) and Z(s) with I = Z(0)+int Z(s) dg(s), quartic and sextic parts."""
import numpy as np
def cum(f,t): return np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(t))])
def tail(f,t): c=cum(f,t);return c[-1]-c
def state(t,ga):
    x=1+t;J=cum(ga,t);S=cum(ga**2,t);E=S[-1];e=E-S
    U=np.where(t>0,J/np.where(t>0,t,1),ga[0]);be=ga-U;P=cum(be**2,t)
    return x,J,S,E,e,U,be,P
def parts(t,ga,F,dF,M=None):
    x,J,S,E,e,U,be,P=state(t,ga);f=F(e);fp=dF(e);b=x
    Qd=b**2*be**2*cum(fp,t)+cum(fp*x**2*ga**2,t)-U**2*cum(fp,t)-2*U*cum(fp*J,t)-cum(fp*J**2,t)
    K2=np.trapezoid(e,t);G=np.trapezoid(f,t);N=np.trapezoid(e*fp-f,t);Pp=be**2;i=np.where(t>0,1/np.where(t>0,t,1),0)
    # direct
    L=cum(Pp*(1+i),t);g=np.exp(L);Q=cum(g*Pp,t);q=Q*i*i;gb=g[-1]-Q[-1]
    I=Q[-1]*(1-G)-F(E)+gb*N+np.trapezoid(q*(Qd-F(E)),t)
    l=E-P;M=M or F;dM=lambda y:(M(y*(1+1e-6)+1e-12)-M(y*(1-1e-6)-1e-12))/(2e-6*y+2e-12)
    T=tail(Qd*i*i,t);z=Pp*(1-G-F(E)*i+T-dM(l)+M(l)*(1+i))+N/(1+t)**2
    Z=tail(z,t)+N/(1+t[-1]);return dict(I=I,Iz=Z[0]+np.trapezoid(Z*np.gradient(g,t),t) if L[-1]<50 else np.nan,Z=Z,K2=K2,G=G,E=E,L=L[-1],t=t,P=P)
if __name__=='__main__':
    from onecone import rate
    F=lambda e:e+e*e/2;dF=lambda e:1+e
    for n in (2000,8000):
        t=np.concatenate([[0],np.geomspace(1e-5,1e5,n)]);v=t/(1+t)
        for A in (.3,1.5):
            # h(v)=A cos 4v : gamma=(h-m1)/x with m1(v)=mean over [v,1]
            h=A*np.cos(4*v);m=np.where(v<1,A*(np.sin(4)-np.sin(4*v))/4/np.maximum(1-v,1e-300),h);ga=(h-m)/(1+t);p=parts(t,ga,F,dF)
            xx=np.linspace(0,1,6401);r=rate(xx,A*np.cos(4*xx),1.,1.);print(n,A,p['I'],p['Iz'],'onecone',r[0],'G',p['G'],r[2],'minZ/Z0',p['Z'].min()/p['Z'][0],p['Z'][0])
