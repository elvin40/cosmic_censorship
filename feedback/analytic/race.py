"""Race on the cone y at the threshold datum s0=1: P(y) = max_{V'} kappa(y,V') * (s_y - 1). kappa = dK/ds at labels (y,V'), s_y - 1 = radius of convergence of K(y,y;.) (nearest singularity is real). P>1 on a cone: with concavity of F, F reaches 0 before s_y.
Also P1 = the same with (E) only: s1 = (1-F)^(-1/2)."""
import numpy as np,sys,ser,dn,ev_lines as EL
from multiprocessing import get_context
def job(a):
    k,N=a;R,f=EL.L()[k];v=np.linspace(0,R,801)
    for it in range(4):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);z=dn.run(v,h*t);c=v[np.nanargmax(z[2])];v=dn.grid(R,N,c,10.**-(2+.5*it),.75)
    h=f(v+1e-300);h*=EL.thr(v,h,1e-15);c=v[np.nanargmax(dn.run(v,h)[2])];x=c-v;P=np.load('out/near_%s_%d.npz'%(k,{300:300,600:500}[N]))['P'];o=[]
    for d in 10**-np.arange(.4,1.95,.1):
        i=int(np.argmin(abs(x-d)));H=np.zeros((N,2));H[:,0]=h;H[:,1]=h;K=ser.run(v,H,False,i)[1][i+1:];lr=np.interp(np.log(x[i]),np.log(P[::-1,0]),np.log(P[::-1,1]));r=np.exp(lr);j=int(np.argmax(K[:,1]));o.append((x[i],K[:,1].max()*r,(v[i+1+j]-v[i])/x[i],K[int(np.argmin(abs(v[i+1:]-c))),1]*r,((1-np.exp(-K[:,0].max()))**-.5-1)/r))
    return '%s N %d | V-y: P(y), (V\'-y)/(V-y) at the maximum, P with V\'=V, (s1-1)/(s_y-1) from (E)\n'%(k,N)+'\n'.join('   %.4f: %.3f  %.2f  %.3f  %.1e'%q for q in o)
if __name__=='__main__':
    with get_context('fork').Pool(4) as Q:
        for r in Q.imap(job,[(k,N) for N in (300,600) for k in ('control','pair')]): print(r,flush=True)
