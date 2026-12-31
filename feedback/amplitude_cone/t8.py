"""Identity dq/dt=2q-2Z_c(X_c'-X_c)^2 for single perturbations dh=x^j, j=1..5, and h itself; relative error = |lhs-rhs|/(sum of abs of the terms). Fit degrees 24, 36, 48 (weighted least squares). Control: Z r^{-1} in place of Z."""
from t7 import *
if __name__=='__main__':
    for n in (0,1,2,3,4,7):
        K=ZK[n]; q=1-K; M=80; o=Ops(M); h,b=bode(K,o); T,Mm,S,f=ops(o,h); L=T+Mm; XQ,Z0=Xmap(o,h,YQ); Xc,Zc=Xmap(o,h,np.array([1.])); xix=1/(2*q*YQ*b['p'])
        for nf in (24,36,48):
            C=np.polynomial.chebyshev.chebvander(2*YQ-1,nf); W_=(YQ**2*np.sqrt(WQ))[:,None]; pin=np.linalg.pinv(W_*C)*W_.T; dC=2*np.polynomial.chebyshev.chebval(2*YQ-1,np.polynomial.chebyshev.chebder(np.eye(nf+1),axis=0)).T; DX=lambda F:dC@(pin@F); r=[]
            for z in ('Z','Z/x'):
                Z=Z0/(YQ if z!='Z' else 1); Zx=DX(Z)
                for v in [o.x**j for j in range(1,6)]+[h]:
                    X=XQ@v; Y=XQ@(L@v); Xx,Yx=DX(X),DX(Y); c1=WQ*Z/xix; c2=WQ*Zx; E=(c1*Xx**2+c2*X*X).sum(); lhs=2*(c1*Xx*Yx+c2*X*Y).sum(); fl=2*Zc[0]*((Xc@(L@v)-Xc@v)[0])**2; r.append(abs(lhs-2*E+fl)/(2*(c1*abs(Xx*Yx)+abs(c2*X*Y)).sum()+2*abs(E)+fl))
            print('n %d fit %d identity rel. errors'%(n,nf),' '.join('%.0e'%a for a in r[:6]),'| control',' '.join('%.0e'%a for a in r[6:]),flush=True)
