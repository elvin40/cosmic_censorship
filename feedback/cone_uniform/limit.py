"""Limit operator on the joined plateaus: d_U y = (3/4) int_{V_c(U)}^V y dV', y=Y_V, Y=0 on U|V|=Z^2/3, one half period = boost U->L U, V->V/L.
(1) discretized operator: entries >=0, spectral radius against L^nu with j_{nu,1}=Z. (2) scaling of the core radius of the backgrounds, chi=1.35. (3) limits for long periods."""
import sys; from scipy.special import jv; from scipy.optimize import brentq; import numpy as np
L=2+3**.5; lL=np.log(L)
def nu1(Z):
    f=lambda n:jv(n,Z); g=np.linspace(Z,0,4001); v=f(g); i=np.where(v[:-1]*v[1:]<0)[0][0]; return brentq(f,g[i+1],g[i])     # largest nu>0 with J_nu(Z)=0: Z=j_{nu,1}
def op(Z,n=400,nt=1200):                                                  # state y on w=|V| in cells of [0,Wc(U)], Wc=Z^2/(3U), U from 1 to L; grid uniform in w at the start
    Wc=lambda U:Z*Z/(3*U); w=(np.arange(n)+.5)*Wc(1)/n; dw=w[1]-w[0]; M=np.eye(n); Us=np.linspace(1,L,nt+1); dU=Us[1]-Us[0]
    G=lambda U:.75*dw*np.triu(np.ones((n,n)))*np.clip((Wc(U)-(w-dw/2))/dw,0,1)[None,:]     # Y(w)=int_w^{Wc} y
    for U in Us[:-1]: k1=G(U)@M; k2=G(U+dU)@(M+dU*k1); M=M+dU/2*(k1+k2)
    R=np.zeros((n,n)); s=w/L; j=np.clip(np.searchsorted(w,s)-1,0,n-2); t=np.clip((s-w[j])/dw,0,1); R[np.arange(n),j]=1-t; R[np.arange(n),j+1]=t; return R@M/L   # y(V)=Y_V: new variable V'=L V
if __name__=='__main__':
    print('(1) Z, smallest entry, spectral radius -> exponent log(rho)/log L, nu from Bessel')
    for Z in (3.,5.,7.74,11.67,15.57): A=op(Z); r=max(np.linalg.eigvals(A).real); print('   %.2f  %.1e  %.4f  %.4f'%(Z,A.min(),np.log(r)/lL,nu1(Z)))
    print('(3) Z=cH, c=2.06: H, nu, rate, exponent of Y on C at delta after the core minimum (3U/(2(nu+1)))')
    for H in (5.66,7.51,9.37,15,30,60,200): Z=2.06*H; n=nu1(Z); print('   H %.2f nu %.2f nu/Z %.3f rate %.3f'%(H,n,n/Z,1+n*lL/H),'limit rate %.3f'%(1+2.06*lL))
    from img import *
    print('(2) phase of the front = argmin a_C; U=2H/(L-1)+2(t-t_front); Z(t)=sqrt(6 U log(1/(1.35 rc))) from 0.05H to 0.95H after min rc')
    for key in ('2','3','4','5'):
        a=CASES[key].split(); s=BG(a[0],*map(int,a[1:4]),float(a[4])); rc=uclock(s)/2; n=s.m; i0=rc[:-1].argmin(); f=s.a[:-1].argmin(); off=((i0-f)%n)*s.H/n
        tt=np.arange(int(.1*n),int(.95*n),n//10)*s.H/n; U=2*s.H/(L-1)+2*(off+tt); r=rc[((tt/s.H*n).round().astype(int)+i0)%n]; Z=np.sqrt(6*U*np.log(1/(1.35*r))); i9=int(round(.9/s.H*n)); Z9=np.sqrt(6*(2*s.H/(L-1)+2*(off+.9))*np.log(1/(1.35*rc[(i0+i9)%n])))
        print('   sol',key,'H %.3f front to min rc: %.2f (%.3f H) min rc %.4f x0=1.7rc(t0) %.4f | Z/H:'%(s.H,off,off/s.H,rc.min(),1.7*rc[(i0+i9)%n]),np.round(Z/s.H,2),'mean Z %.2f, at t0 %.2f'%(Z.mean(),Z9))
