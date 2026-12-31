"""Cross term with the charge law. X=int_0^V (zeta*Phi/r) eta dr, Phi(r)=int_r^V e^A/int_0^V e^A, eta=s d_s zeta - zeta at fixed r; X = kappa/2-K-T. Charge law: int r eta dr=0."""
from sturm import *
if __name__=='__main__':
    for nm in ('v','v^3','1-(1-v)^6','1-(1-v)^12','cos 4pi v','sin 12v','pulse','two pulses, opposite','step','stored minimizer cos'):
        gr,f=data()[nm]
        for N in (401,801):
            v,vp=gr(N);h=f(v)-f(v)[0]
            if N==401: s=thr(v,vp,h)
            for fr in (.3,.9):
                e=1e-3;P=[ray(v,vp,s*fr*(1+t)*h) for t in (-e,0,e)];V=v[-1];R=np.linspace(0,1,4001)[1:]*P[1][0][-1];z=[CS(p[0],p[1])(R) for p in P];eta=(z[2]-z[0])/(2*e)-z[1];r,zz,A,l=P[1];A=CS(r,A)(R);eA=np.exp(A);d=R[1]-R[0];cum=np.cumsum(eA)*d;Ph=1-cum/cum[-1];q=z[1]*Ph/R;I=lambda g:np.trapezoid(g,R)
                X=I(q*eta);K=np.log(cum[-1]/R[-1]);kap=(np.log(P[2][3][-1])-np.log(P[0][3][-1]))/(2*e);mean=I(A*eA)/I(eA);c=I(q*R)/I(R*R);n=lambda g:np.sqrt(I(g*g));m=np.abs(eta)>1e-3*np.abs(eta).max();sg=np.sign(eta[m]);ch=int(np.sum(sg[1:]!=sg[:-1]));p=q/R
                i0=[i for i in np.nonzero(m)[0][1:] if eta[i]*eta[i-1]<0];ok='-'
                if ch==1: j=np.nonzero(m)[0][1:][np.nonzero(sg[1:]!=sg[:-1])[0][0]];ok=bool(np.all((p-p[j])[m]*eta[m]>=-1e-6*np.max(np.abs((p-p[j])[m]*eta[m]))))
                print('%-22s N%d %.1f charge %.1e | X %.4g gap %.4g | |r|-proj removes %.2f of |q|^2 | cos(q-cr,eta) %.2f | sign changes %d single-crossing %s'%(nm,N,fr,I(R*eta)/I(np.abs(R*eta)),X,kap/2-mean,c*c*I(R*R)/I(q*q),X/(n(q-c*R)*n(eta)),ch,ok),flush=True)
