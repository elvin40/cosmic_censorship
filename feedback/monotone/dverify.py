"""independent exact check of dimser.py at orders 1,2,3 in sigma: the ingoing constraint d_y[log lam+log c-log nu]=-r phi_y^2/nu is not used by the algorithm; it must hold as a polynomial identity. Then the integer datum with 2c1c3<c2^2 in D=7"""
from dimser import *
def logs(a,n):
    l=[Z]
    for m in range(1,n): l.append(a[m]-sum((i*l[i]*a[m-i] for i in range(1,m)),Z)/m)
    return l
def check(p0,D,n=3):
    K,p,lam,eta,e=dcoeffs(p0,n,D,True);N=n+1;rho=[L(z,0) for z in lam];il=expo(K,N);nu,c=nuc(K,rho,lam,il,p,N,eta)
    P=p+[Z];q=[conv(nu,P,m) for m in range(N)];fy=conv_all(power(rho,-e,N),[e*L(conv(power(rho,e-1,N),q,i),e-1) for i in range(N)],N)
    ln,lc=logs(nu,N),logs(c,N);inu=expo([-z for z in ln],N);f2=conv_all(fy,fy,N);R=conv_all(rho,conv_all(f2,inu,N),N)
    return [dv(-K[m]+lc[m]-ln[m])+X*R[m-1]==0 for m in range(1,N)]
if __name__=='__main__':
    v=Y+X
    for D in ('7/2',4,7,8,20): print('D',D,'constraint at orders 1,2,3:',check(1-3*v+2*v**2,fmpq(*map(int,str(D).split('/')))))
    co=(1716,-5548,6265,-2412);p0=sum((q*v**k for k,q in enumerate(co)),Z);print('datum itself, D=7:',check(p0,fmpq(7)))
    c=dcoeffs(p0,3,7);q=[E(z,fmpq(1,20),1) for z in c];print('D=7 label (1/20,1): 2c1c3/c2^2=',float(2*q[0]*q[2]/q[1]**2),'exact sign of 2c1c3-c2^2:',(2*q[0]*q[2]-q[1]**2>0)*2-1,'c1,c2,c3=',[float(z) for z in q])
