"""Item 13: order in s on 4 lines with dn.py (labels (y,v)): K, r, gbar, g, mu, m at fixed (y,v) and fixed (u,v). Pairs of s as in the author's table. A violation: wrong-direction change >1% of the largest change, at 1000 and 2000 rays, within a factor 2."""
import sys,os,numpy as np
from multiprocessing import get_context
sys.path.insert(0,'../scan');H=os.getcwd();os.chdir('../scan');import ev,lines,json;os.chdir(H);import dn
C=json.load(open('../scan/changes.json'));X=[.1,.3,.5,.7,.85,.95,.99,.9999,1.02,1.1,1.3,1.7]
def fields(v,h0):
    """dn.run in numpy (uses dn.rhs) with records on every second cone"""
    N=len(v);h=h0.copy();K=np.zeros(N);k1=np.zeros(N);f1=k1.copy();k2=k1.copy();f2=k1.copy();o=np.zeros(3);u=0.;U=np.full(N,np.nan);U[0]=0;keep={}
    for i in range(N-1):
        dn.rhs(v,h,K,i,N,k1,f1,o)
        if not o[0]<.995: break
        if i%2==0:
            lam=np.exp(-K[i:]);d=np.diff(v[i:]);dr=d*(lam[1:]+lam[:-1])/2;r=np.r_[0,np.cumsum(dr)];hh=h[i:];ph=np.r_[hh[0],np.cumsum(dr*(hh[1:]+hh[:-1])/2)/r[1:]];q=(hh-ph)**2;q[1:]/=r[1:];q[0]=0;g=np.exp(np.r_[0,np.cumsum(dr*(q[1:]+q[:-1])/2)]);gb=np.r_[1,np.cumsum(dr*(g[1:]+g[:-1])/2)/r[1:]]
            F=np.full((6,N),np.nan);F[:,i:]=[K[i:],-r,gb,g,1-gb/g,r*(1-gb/g)/2];keep[i]=(u,F[:,::N//200])
        d=v[i+1]-v[i];hp=h+d*f1;Kp=K+d*k1;dn.rhs(v,hp,Kp,i+1,N,k2,f2,o)
        if not np.isfinite(o[0]): break
        k0=K[i];h[i+1:]+=d*(f1+f2)[i+1:]/2;K[i+1:]+=d*(k1+k2)[i+1:]/2;u+=d*(np.exp(-k0)+np.exp(-K[i+1]));U[i+1]=u
    return keep,K,U
def one(z):
    l,N=z;R,f=lines.L[l];s0=C[l]['changes'][0][1];v=np.linspace(0,R,N+1);h=np.r_[0,f(v[1:])];h[0]=h[1]+(h[1]-h[2]);p=None;out={};ug=np.linspace(0,2*R,60)[1:-1];ii=[int(q*N/2)*2 for q in np.linspace(.02,.98,50)]
    for x in X:
        k,K,U=fields(v,s0*x*h);lab={j:k[i][1] for j,i in enumerate(ii) if i in k};us=np.array([k[i][0] for i in sorted(k)]);Fs=[k[i][1] for i in sorted(k)];uf={}
        for j,t in enumerate(ug):
            a=np.searchsorted(us,t)
            if 0<a<len(us): w=(t-us[a-1])/(us[a]-us[a-1]);uf[j]=(1-w)*Fs[a-1]+w*Fs[a]
        if p:
            for fr,A,B in(('lab',p[1],lab),('uv',p[2],uf)):
                d=[B[i]-A[i] for i in B if i in A]
                if d: d=np.array(d);out[(l,p[0],x,fr)]=[(np.nanmax(d[:,q]),max(0,-np.nanmin(d[:,q]))) for q in range(6)]
            ok=np.isfinite(p[4])&np.isfinite(U);kk=(K-p[3])[ok];uu=(p[4]-U)[ok];out[(l,p[0],x,'arr')]=[(kk.max(),max(0,-kk.min())),(uu.max(),max(0,-uu.min()))]
        p=(x,lab,uf,K,U)
    return N,out
if __name__=='__main__':
    with get_context('fork').Pool(4) as p: R=p.map(one,[(l,N) for N in (2000,1000) for l in ('L4','L5','L7','L12')])
    a={};b={}
    for N,o in R: (a if N==1000 else b).update(o)
    for fr,Q in (('uv',('K','-r','gbar','g','mu','m')),('lab',('K','-r','gbar','g','mu','m')),('arr',('K','-U'))):
        for q,n in enumerate(Q):
            ks=[k for k in a if k[3]==fr and k in b];w=lambda D,k:D[k][q][1]/(D[k][q][0]+D[k][q][1]+1e-300);bad=[k for k in ks if w(a,k)>.01 and w(b,k)>.01 and .5<a[k][q][1]/b[k][q][1]<2]
            print(fr,n,'pairs',len(ks),'violations',len(bad),'largest relative wrong step at 2000 rays %.2e'%max(w(b,k) for k in ks),bad[:2])
