"""convergence of the interior formula against the fourth-order series code"""
import sys;sys.path.insert(0,'../review_four');import s4;from cone import *;from split import F
f=lambda v:v**2;m1=lambda v:(1+v+v*v)/3
for Y in (.3,.8):
    v,vp=s4.lin(1.,801);KK,SS,_,_=s4.run(v,vp,s4.ser(f(v),0*v,0*v),True);k=KK[int(round(Y*400)),:,-1];A=1/(1-Y);n,wt=np.polynomial.legendre.leggauss(8);o=[]
    for nc in (40,80,160):
        W=0;W2=0
        for a,u in zip(1+(A-1)*(n+1)/2,wt*(A-1)/2):
            D=A-a;e=np.r_[np.linspace(0,1,nc+1)*D,D+a*(np.geomspace(1,20000,4*nc+1)-1)[1:]];x=a+e;g=np.diff([0]) if 0 else None
            X=lambda x:(f(1-1/x)-m1(1-1/x))/x;y=a+(e[1:]+e[:-1])/2;g=jn.array(X(y));ej=jn.array(e);p=psi(g,ej,a,nc,0.);W+=u*p[0];r,E,_=F(g,ej,nc);W2+=u*(r[0]+a*r[1]+a*a*r[2]+E**2/2)
        o.append((float(W),float(W2)))
    print('Y',Y,'series',k[2]-k[1]**2/2,'cone formula, and split formula + E^2/2:',o)
