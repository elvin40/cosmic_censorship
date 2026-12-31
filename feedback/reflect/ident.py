"""Check of K_c'(V) = int (lam nu/r^2)(th^2-2mu)/(1-mu) dy on rays (REFLECT.md 2.1), solution of ref.py 1e-3 below threshold."""
import sys;sys.path.insert(0,'../refcode')
from crit import *
f=lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2)
def d4(g):  # derivative in the index
    o=np.gradient(g,edge_order=2);o[2:-2]=(8*(g[3:-1]-g[1:-3])-(g[4:]-g[:-4]))/12;return o
res={}
for N in (401,801):
    v,vp=lin(5.2,N);t=thr(v,vp,f(v));h=t*(1-1e-3)*f(v);A,E,C=go(v,vp,h,store=2)[:3];K=Klog(E,vp[::2])[0];Kc=d4(K)/2/vp[::2]
    H=len(K);D,r,ru,m,k=[A[:,q,0,:] for q in range(5)];I1=np.zeros((H,N))
    for i in range(H):
        j=np.arange(2*i,N)
        if len(j)<7: continue
        rx=D[i,j]+vp[j];mx=d4(m[i,j]);R=r[i,j];M=2*m[i,j]
        with np.errstate(all='ignore'):
            th2=2*k[i,j]*mx/rx**2;mu=M/R;q=rx*(-ru[i,j])/R**2*k[i,j]/rx*(th2-2*mu)
        q[0]=0;q[0]=3*q[1]-3*q[2]+q[3];I1[i,j]=q
    out=[]
    for V in (1.3,1.9,2.6,3.25,3.9):
        J=int(round(V/5.2*(N-1)));J-=J%2;c=I1[:J//2+1,J];c=c.copy()
        s=c.sum()-(c[0]+c[-1])/2;s*=2/vp[J];neg=np.minimum(c,0).sum()*2/vp[J]
        out.append((V,Kc[J//2],s,neg))
    print(N,'V, dK_c/dV direct, by the formula, negative part');[print('   %.2f %12.6f %12.6f %12.6f'%o) for o in out]
