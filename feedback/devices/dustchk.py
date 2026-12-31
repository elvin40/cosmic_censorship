"""ingoing null dust, data scaled on a finite cone: (i) code with e=1e-6 against the ODE Y_v=(g-<g>)Y^2/(v(v-<g>Y)), v-r=<g>Y, Y=y at v=V1; (ii) sign of the Taylor coefficients of 1-lam in sigma"""
import numpy as np;from fam import *
v=np.linspace(0,1,401);V1=.4;y=.3;z=np.clip((v-V1)/.6,0,1);X=z**2*np.sin(9*z)
KK=run(v,np.where(v>0,X*2.5,0)+0j,1e-6,1.,1.,True)[1].real;lam=np.exp(-KK[120])
M=9;m=np.zeros((M,401));mul=lambda a,b:np.array([sum(a[q]*b[n-q] for q in range(n+1)) for n in range(M)])
def inv(a):
    c=np.zeros_like(a);c[0]=1/a[0]
    for n in range(1,M): c[n]=-sum(a[q]*c[n-q] for q in range(1,n+1))/a[0]
    return c
cum=lambda f:np.concatenate([np.zeros((len(f),1)),np.cumsum(.5*(f[:,1:]+f[:,:-1])*np.diff(v),1)],1)
L=cum(np.where(v>V1,X**2/np.maximum(v,.1),0)[None])[0]
import math
g=np.array([L**n/math.factorial(n) for n in range(M)]);gb=cum(g);gb[:,1:]/=v[1:];gb[0,0]=1
i0=160;Y=np.zeros((M,401));Y[0]=y;x=v.copy();x[0]=1
def F(Y,j):
    a=lambda A:A[:,j:j+1];d=-mul(a(gb),Y);d[0]+=x[j];return mul(a(g)-a(gb),mul(mul(Y,Y),inv(d)))[:,0]/x[j]
for j in range(i0,400):
    a=F(Y[:,j:j+1],j);b=F((Y[:,j]+a*(v[j+1]-v[j]))[:,None],j+1);Y[:,j+1]=Y[:,j]+.5*(a+b)*(v[j+1]-v[j])
R=mul(gb,Y);d=-R;d[0]+=x;a0=mul(g,inv(gb+np.where(v==0,0,0)));a0[0]-=1;w=mul(a0,mul(R,inv(d)))
print('smallest coefficient of w, orders 1..8, v>V1:',w[1:,i0+2:].min(1));s2=2.5**2
for j in(240,320,400): print('v',v[j],'code 1-lam',1-lam[j],'series',sum(w[n,j]*s2**n for n in range(M)),'last term',w[-1,j]*s2**8)
