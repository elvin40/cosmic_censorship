"""Item 8: K2(v)=int_0^v (v-y)^-2 int_y^v theta0^2 dw dy by direct quadrature against the s^2 coefficient of a fit K/s^2=K2+K4 s^2 (dn.py). Item 11: minimum of kappa_y=d_y(s d_s K) at fixed label v (dn.py, own finite differences)."""
import sys,os,numpy as np
sys.path.insert(0,'../scan');H=os.getcwd();os.chdir('../scan');import ev,lines;os.chdir(H);import dn
from order4 import fields
def K2(v,h,j):
    H=np.r_[0,np.cumsum((h[1:]+h[:-1])/2*np.diff(v))];q=np.zeros(j+1)
    for i in range(j):
        w=v[i:j+1];th=np.r_[0,h[i+1:j+1]-(H[i+1:j+1]-H[i])/(w[1:]-w[0])];q[i]=np.trapezoid(th**2,w)/(w[-1]-w[0])**2
    return np.trapezoid(q,v[:j+1])
for l in ('L1','L5','L12'):
    R,f=lines.L[l]
    for N in (1000,2000,4000):
        v=np.linspace(0,R,N+1);h=np.r_[0,f(v[1:])];h[0]=h[1]+(h[1]-h[2]);js=[int(N*q) for q in (.2,.5,.95)];a=np.abs(h).max();S=np.array([.02,.03,.04,.05])/a
        Y=np.array([dn.run(v,s*h)[2][js]/s**2 for s in S]);c=[np.polyfit(S**2,Y[:,i],2)[-1] for i in range(3)];print(l,N,'K2 quadrature',['%.7g'%K2(v,h,j) for j in js],'fit',['%.7g'%x for x in c])
p=.227777427554514
for N in (1000,2000,4000):
    v=np.linspace(0,3,N+1);h=ev.gauss(v,p,.35)
    for s in (.7,.95):
        d=1e-3;A,B=[fields(v,h*s*x)[0] for x in (1-d,1+d)];ks=sorted(set(A)&set(B));o=[(B[i][1][0]-A[i][1][0])/(2*d) for i in ks];m=9;at=0
        for a in range(1,len(ks)):
            z=(o[a]-o[a-1])/(v[ks[a]]-v[ks[a-1]]);z=z[np.arange(len(z))*(N//200)>ks[a]+N//50]
            if len(z) and np.nanmin(z)<m: m=np.nanmin(z);at=v[ks[a]]
        print('N',N,'s',s,'min kappa_y %.5f at y=%.3f'%(m,at),flush=True)
