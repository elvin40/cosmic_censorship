"""Race above a naked amplitude s0 (threshold of the domain [0,Rin]). For a cone y<V: s_y = first s at which the ray y is singular = threshold of the data cut at y. t_y = first s at which a sphere with mu>=.995 exists on a cone <=y, bisected in log(s-s0).
rho(y)=(t_y-s0)/(s_y-s0). rho<1: every s in [t_y,s_y) is trapped. Also label ratio of the trapped ray, (v_trap-y)/(V-y), and P(y)=max kappa*(s_y/s0-1)."""
import sys;from lines2 import *
import numba as nb
from multiprocessing import get_context
@nb.njit(cache=True,error_model='numpy')
def trap(v,h0,top,muth=.995):
    """max mu on cones <=top, ray index where mu>=muth first; -1 if none; -2 overflow"""
    N=len(v);h=h0.copy();K=np.zeros(N);a=np.zeros(N);b=np.zeros(N);c=np.zeros(N);e=np.zeros(N);o=np.zeros(3)
    for i in range(top+1):
        dn.rhs(v,h,K,i,N,a,b,o)
        if not np.isfinite(o[0]): return -2,i,K
        if o[0]>=muth:
            r=0.;J=0.;Lg=0.;I=0.;gp=1.;qp=0.
            for j in range(i+1,N):
                dr=(v[j]-v[j-1])*(np.exp(-K[j])+np.exp(-K[j-1]))/2;r+=dr;I+=dr*(h[j]+h[j-1])/2;t=h[j]-I/r;q=t*t/r;Lg+=dr*(q+qp)/2;g=np.exp(Lg);J+=dr*(g+gp)/2;qp=q;gp=g
                if 1-J/r/g>=muth: return j,i,K
        if i==top: break
        d=v[i+1]-v[i];dn.rhs(v,h+d*b,K+d*a,i+1,N,c,e,o)
        if not np.isfinite(o[0]): return -2,i,K
        for j in range(i+1,N): h[j]+=d*(b[j]+e[j])/2;K[j]+=d*(a[j]+c[j])/2
    return -1,top,K
def job(a):
    k,N=a;R,f,Rin=L()[k];Rin=Rin or R;v=np.linspace(0,R,801)
    for it in range(4):
        g=v<=Rin;h=f(v+1e-300);t=EL.thr(v[g],h[g],1e-15);c=v[np.nanargmax(dn.run(v[g],h[g]*t)[2])];v=dn.grid(R,N,c,10.**-(1.5+.5*it),.75)
    g=v<=Rin;h=f(v+1e-300);s0=EL.thr(v[g],h[g],1e-15);V=v[np.nanargmax(dn.run(v[g],h[g]*s0)[2])];o=[]
    for d in 10**-np.arange(.4,2.65,.15)*min(1,V):
        i=int(np.argmin(abs(V-v-d)));n=i+1;sy=EL.thr(v[:n],h[:n],1e-15);E=sy/s0-1
        if E<1e-12: break
        hit=lambda x:trap(v,h*s0*(1+x),i)
        if hit(E*(1-1e-6))[0]==-1: o.append((d,E,9.,0,0,0));continue
        lo,hi=np.log(E)-40,np.log(E*(1-1e-6))
        for _ in range(40):
            m=(lo+hi)/2
            if hit(np.exp(m))[0]==-1: lo=m
            else: hi=m
        j,ii,_=hit(np.exp(hi));e=1e-3*np.exp(hi);x=(trap(v,h*s0*(1+e),i)[2]-trap(v,h*s0*(1-e),i)[2])/(2*e)
        o.append((V-v[i],E,np.exp(hi)/E,(v[j]-v[ii])/(V-v[ii]) if j>0 else j,(v[j]-V)/(V-v[ii]) if j>0 else j,x[i+1:].max()*E))
    return '%s N %d s0 %.10f V %.6f\n'%(k,N,s0,V)+'\n'.join('  V-y %.4f  s_y/s0-1 %.2e  rho %.3f  trapped ray (v-y)/(V-y) %.2f, (v-V)/(V-y) %.2f  P %.2f'%q for q in o)
if __name__=='__main__':
    J=[(k,N) for N in (400,800) for k in L()]
    with get_context('fork').Pool(8) as P,open('race2_%s.log'%(sys.argv[1] if len(sys.argv)>1 else 'a'),'w') as fh:
        for r in P.imap(job,J): print(r,file=fh,flush=True)
