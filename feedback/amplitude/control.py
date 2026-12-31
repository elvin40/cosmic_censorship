"""Controls. (1) K=1/3 interior: spectral content of the amplitude direction; (2) direct derivative dK along s*h for the exact K=1/3 data; (3) sigma model: blueshift exponent on the past cone."""
import sys,os; sys.dont_write_bytecode=True
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../exit_echo',D+'/../refcode',D+'/../parity']
import ss_spectrum as S, ref
for N in (28,40,52):
    H,k,o,it,res=S.solve(3**-.5,N); x,DD,I,A=o; J=S.jac(H,o); w,V=np.linalg.eig(J); i1=np.argmin(abs(w-1)); H0=H-H[0]
    E=x*(DD@H); E=E+k                                   # E_tr=d_T Z+x d_x Z, Z=kT+H(x)
    c=np.linalg.solve(V,H0.astype(complex)); al=np.real(c[i1]*V[1,i1])/(E[1])
    r=[]
    for T in (0,1,2,3):
        from scipy.linalg import expm
        y=expm(T*J)@(H0-al*E); y=y-y[0]; r.append(abs(y).max())
    print('K=1/3 N',N,'alpha (coefficient of the shift of u_*) %.6f'%al,'residual e^{1}check %.1e'%abs(J@E-E).max(),'sup of rest (mod constants) at T=0,1,2,3:',np.array(r),'rates',np.round(-np.diff(np.log(r)),3),flush=True)
from numpy.polynomial import chebyshev as C
for N in (801,1601):
    H,k,o,_,_=S.solve(3**-.5,52); x=o[0]; gb=S.fields(H,o)[3]; p=C.Chebyshev.fit(x,H,30); from scipy.optimize import brentq
    xc=brentq(lambda z:np.interp(z,x,gb)/2-z,.8*x[-1],x[-1]); v,vp=ref.clus(1.03,N,1.,1e-6,.8); h=p(v*xc)[None]; Aa,Ee,Cc,T,last,m=ref.go(v,vp,np.r_[h,h],store=0,jump=.7); y=v[::2]; Kc=ref.Klog(Ee,vp[::2]); g=(np.isfinite(Kc[0]))&(y<v[last]-1e-9)&(y>0)
    y=y[g];K,d=Kc[0][g],Kc[1][g]; V=y[-1]+0; f=lambda V:np.std((K+.5*np.log(V-y))[-60:-5]); from scipy.optimize import minimize_scalar
    V=minimize_scalar(f,bounds=(y[-4],y[-4]+.05),method='bounded',options=dict(xatol=1e-12)).x
    print('K=1/3 evolution N',N,'last regular cone',y[-1],'fitted V %.7f'%V); 
    for e in (.3,.1,.03,.01,.003,.001,3e-4):
        j=np.argmin(abs(V-y-e)); print('   V-y %.2e K %.4f K+log(V-y)/2 %.4f  dK %.4e  dK*(V-y) %.4f  dK/(2(e^K-1)) %.3f'%(V-y[j],K[j],K[j]+.5*np.log(V-y[j]),d[j],d[j]*(V-y[j]),d[j]/2/np.expm1(K[j])))
import sigma as G
for n,als in ((0,(.03,)),(1,(.05,)),(2,(.05,))):
    a=G.slopes()[n];L=[10.,3e-2,1e-4][n]
    for N in ((40,56) if n<2 else (60,76)):
        o=G.grid(N,1.12**2,L); vv=G.start(n,o,a)
        for q in np.linspace(0,als[0],4)[1:]: vv=G.newton(vv,q,o)
        rc,Fc,b,Ac=G.horizon(vv,als[0],o); al=als[0]
        print('sigma model n',n,'N',N,'alpha',al,'A=1-2m/r on C %.10f'%Ac,'1-2 alpha sin^2 F on C %.10f'%(1-2*al*np.sin(Fc)**2),'blueshift rate kappa=(1-2 alpha sin^2F)/A-1 = %.1e'%((1-2*al*np.sin(Fc)**2)/Ac-1),'naive m/(r A)*2 = %.4f'%(1/Ac-1),G.exterior(b,al)[0],flush=True)
