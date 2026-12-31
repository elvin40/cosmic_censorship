"""Criterion (M), RANGE.md 3.4: no regular solution if (r2-M2)/r2 < J(t,m1), t=r1/r2, m1=M1/r2,
J = sup_{beta,rho0} int_{rho0}^1 exp(-(1+beta) m1/(rho-t)) (1-(1+1/beta) log(rho/(rho-1+t))) d rho.  m1=0, beta=inf is (T). M1 <= r1 gives the universal constant g0 = sup_t J(t,t)."""
import numpy as np,upper
from upper import *
B=np.r_[np.geomspace(.3,60,60),1e9]
def J(t,m1,n=1500,up=False):
    """m1 array. lower sums: the exponential is increasing in rho, the bracket is increasing in rho; so the left value on each cell is a lower bound"""
    lo=max(1-t,t)*(1+1e-9);r=np.linspace(lo,1,n+1)[:-1];h=(1-lo)/n;L=np.log(r/(r-1+t));o=np.zeros(len(m1))
    for b in B:
        k=np.maximum(1-(1+1/b)*L,0)
        if k[-1]<=0: continue
        g=k>0;e=np.exp(-np.outer((1+b)*np.asarray(m1),1/(r[g]-t))) if b<1e8 else (np.asarray(m1)[:,None]==0)*np.ones(g.sum());o=np.maximum(o,(e*k[g]).sum(1)*h)
    return o
if __name__=='__main__':
    tt=np.linspace(.38,.95,115);g=[J(t,np.array([t]))[0] for t in tt];i=int(np.argmax(g));g0=g[i];print('g0 =',g0,'at t',tt[i],' 1500->6000 cells',J(tt[i],np.array([tt[i]]),6000)[0])
    m=np.r_[0,np.geomspace(1e-3,1,120)];tab=np.array([J(t,m,400) for t in tt])
    from scipy.interpolate import RegularGridInterpolator as RG
    for n in P:
        R,h,hp=P[n];x=np.unique(np.r_[0,np.geomspace(R*1e-5,R,2500),np.linspace(0,R,3001)]);H=h(x);ph=np.r_[H[0],cum(H-H[0],x)[1:]/x[1:]+H[0]];A=cum(np.r_[0,(H-ph)[1:]**2/x[1:]],x)
        def Y(s):                       # r - M = r*N
            d=s*s*np.diff(A);w=np.diff(x);q=np.where(d>1e-8,-np.expm1(-d)/np.where(d>1e-8,d,1),1-d/2)*w;I=np.zeros(len(x));E=np.exp(-d)
            for i in range(len(d)): I[i+1]=I[i]*E[i]+q[i]
            return I
        # universal constant: smallest s with min N < g0 (monotone in s)
        f=lambda s:(Y(s)[1:]/x[1:]).min()
        lo,hi=1.,1e7
        for _ in range(50):
            c=np.sqrt(lo*hi);lo,hi=(lo,c) if f(c)<g0 else (c,hi)
        # data-dependent (M) on a grid of s
        u=np.unique(np.linspace(1,len(x)-1,500).astype(int));s=S0[n];y0=Y(s);ok=[];ss=[]
        while s<min(1.05*hi,3e4*S0[n]):
            s1=s*1.03;y1=Y(s1);r2=x[u][None,:];hit=False
            for k,t in enumerate(tt[::2]):
                r1=t*x[u];y1i=np.interp(r1,x,y1);m1=np.maximum(r1-y1i,0)/x[u]*1.0005+1e-6;j=np.interp(m1,m,tab[2*k]) ;kk=np.minimum(np.searchsorted(m,m1),len(m)-1);j=tab[2*k][kk]   # J decreasing in m1: next node
                if np.any(y0[u]/x[u]*1.0005<j): hit=True;break
            ok.append(hit);ss.append(s/S0[n]);s=s1;y0=y1
        ok=np.array(ok);ss=np.array(ss);f_=np.flatnonzero(np.diff(np.r_[0,ok.astype(int),0]));print(n,'universal g0: all s/s* >= %.4g'%(hi/S0[n]),' (M) holds on',[(round(float(ss[a]),3),round(float(ss[b-1])*1.03,1)) for a,b in zip(f_[::2],f_[1::2])],flush=True)
