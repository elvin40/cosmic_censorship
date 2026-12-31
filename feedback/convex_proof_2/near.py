"""Full Hessian of K(V;h) very near the threshold, tents clustered at the singular ray v* (index-space tents on dn.grid). Smallest eigenvalue of Hess K, and of Hess K - dK dK^T, relative to Hess K2 (same scheme, h=0).
usage: near.py M q line eps1,eps2,..."""
import sys;sys.path[:0]=['../convex_proof','../pairing','../review_scan','../scan']
from fullhess import *
def analyse(v,h,B,q,J,tag):
    W,_=H_all(v,0*h,B,J);H,G=H_all(v,h,B,J);K0=dn.run(v,h)[2][J];o=[]
    for a in range(len(J)):
        m=int(np.ceil(J[a]/q))+1;d=1/np.sqrt(np.diag(W[a])[:m]);w,U=np.linalg.eigh(W[a][:m,:m]*np.outer(d,d));k=w>1e-9*w[-1];T=d[:,None]*U[:,k]/np.sqrt(w[k])
        X=T.T@H[a][:m,:m]@T;g=T.T@G[:m,a];e,Z=np.linalg.eigh(X);z=T@Z[:,0];f=np.linalg.eigvalsh(X-np.outer(g,g))[0]
        o.append((v[J[a]],K0[a],e[0],f,v[min(np.argmax(np.abs(z))*q,len(v)-1)],m-k.sum()))
    for x in o: print(tag,'V %.6f K %.4f | min eig Hess K %.4f | minus dKdK %.4f | peak of direction at %.5f | dropped %d'%x,flush=True)
    return np.array(o)
def centre(R,f,N=801,last=1e-8):
    v=np.linspace(0,R,N);c=None
    for e in 10.**-np.arange(2,1-np.log10(last)):
        if c is not None: v=dn.grid(R,N,c,.3*e**.374,.7)
        h=f(v+1e-300);t=EL.thr(v,h,1e-13);K=dn.run(v,h*t*(1-e))[2];i=np.nanargmax(K);p=np.polyfit(v[i-1:i+2]-v[i],K[i-1:i+2],2);c=v[i]-p[1]/2/p[0]
    return c
if __name__=='__main__':
    M,q=int(sys.argv[1]),int(sys.argv[2]);N=M*q+1;B=tents(M,q)
    for k in sys.argv[3].split(','):
        R,f=EL.L()[k];c=centre(R,f)
        for e in map(float,sys.argv[4].split(',')):
            v=dn.grid(R,N,c,.3*e**.374,.7);h=f(v+1e-300);t=EL.thr(v,h,1e-13);h=h*t*(1-e);r=dn.run(v,h);p=np.nanargmax(r[2]);s=e**.374
            J=np.unique(np.searchsorted(v,[c+x*s for x in (-10,-3,-1,-.5,-.25,0,.25,.5,1,3,10)]+[R]).clip(q*4,N-1))
            analyse(v,h,B,q,J,'%s eps %.0e N %d v* %.6f Kmax %.3f at %.6f'%(k,e,N,c,r[2][p],v[p]))
