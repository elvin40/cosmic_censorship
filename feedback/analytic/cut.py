"""Domain cut at R below the critical ray: at s_R the first singular ray is the end ray R itself. K(y,y;s_R) against R-y; radius of convergence at s_R. max mu on the outer part of the cones."""
import numpy as np,ser,ev_lines as EL,dn
from multiprocessing import get_context
def job(a):
    k,R,N=a;f=EL.L()[k][1];v=dn.grid(R,N,R,1e-4,.75);h=f(v+1e-300);t=EL.thr(v,h,1e-15);z=dn.run(v,h*t);K=z[2];x=R-v;w=10**-np.arange(.5,4.1,.5);y=np.interp(-w,-x,np.where(np.isfinite(K),K,0));M=16
    H=np.zeros((N,M));H[:,0]=h*t;H[:,1]=h*t*1e-3;C,_=ser.run(v,H,False,N-1);n=np.arange(1,M);r=[]
    for q in w[:-1]:
        i=int(np.argmin(abs(x-q)));c=C[i][1:];g=np.polyfit(n[7:],np.log(np.abs(c*n))[7:],1)[0];r.append(np.exp(-g)*1e-3)
    return '%s R %.2f N %d s_R %.8f max mu %.4f | K at R-y=10^-.5..-4: %s | dK/dlog10/2.303: %s | radius: %s'%(k,R,N,t,z[4],' '.join('%.2f'%q for q in y),' '.join('%.2f'%q for q in np.diff(y)/np.log(10)/.5),' '.join('%.2e'%q for q in r))
if __name__=='__main__':
    with get_context('fork').Pool(4) as P:
        for r in P.imap(job,[(k,R,N) for k,R in (('control',1.4),('control',1.8),('pair',1.5),('rand1',4.)) for N in (300,600)]): print(r,flush=True)
