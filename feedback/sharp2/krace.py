"""Race test at the exact weak self-similar datum (k-family, s0=1, V=1), which is rough at the cone. Exterior h(1)-b*min(1,((r-1)/.3)^e), e=k2/(1-k2). Grid clustered at 1 over many scales.
Prints: outcome of [0,1] for s around 1, max mu on cones y<1 at s=1 with exterior, then s_y, rho, P as in race2.py, and the slope of log(s_y-1) against log(1-y) (linear theory: 2k2/(1-k2))."""
from race2 import *
def job2(a):
    k2,N,b=a;e=k2/(1-k2);f0=kfam(k2);h1=float(f0(np.array([1.]))[0]);R=1.6;co={.05:1e-13,.1:1e-12,.2:1e-9,.3:1e-7}[k2]
    v=dn.grid(R,N,1.,co,.8);v[np.argmin(abs(v-1))]=1.;h=np.where(v<=1,f0(np.minimum(v,1.)),h1-b*np.minimum(1,(np.maximum(v-1,0)/.3)**e));n1=int(np.argmin(abs(v-1)))+1
    s0=EL.thr(v[:n1],h[:n1],1e-13);out='k2 %.2f N %d b %.2f: threshold of [0,1] s0 %.6f'%(k2,N,b,s0)
    i=int(np.argmin(abs(1-v-1e-3)));j,ii,K=trap(v,h*s0,i);out+=' | at s0, cones up to 1-y=1e-3: '+('no trapped sphere' if j==-1 else 'mu>=.995 on ray %.4f cone %.4f (code %d)'%(v[max(j,0)],v[ii],j))
    P=[]
    for d in 10**-np.arange(.5,6.1,.5):
        i=int(np.argmin(abs(1-v-d)));n=i+1;sy=EL.thr(v[:n],h[:n],1e-12);E=sy/s0-1
        if E<1e-9: break
        hit=lambda x:trap(v,h*s0*(1+x),i)[0]
        lo,hi=np.log(E)-30,np.log(E*(1-1e-5))
        if hit(np.exp(hi))==-1: rho=9.
        else:
            for _ in range(35):
                m=(lo+hi)/2
                if hit(np.exp(m))==-1: lo=m
                else: hi=m
            rho=np.exp(hi)/E
        q=1e-4*E;x=(trap(v,h*s0*(1+q),i)[2]-trap(v,h*s0*(1-q),i)[2])/(2*q);P.append((1-v[i],E,rho,x[i+1:].max()*E,(1-v[i])*x[i+1:].max()))
    P=np.array(P);sl=np.polyfit(np.log(P[:,0]),np.log(P[:,1]),1)[0] if len(P)>2 else np.nan
    return out+' | slope %.3f (theory %.3f)\n'%(sl,2*k2/(1-k2))+'\n'.join('   1-y %.1e  s_y/s0-1 %.2e  rho %.3f  P %.2f  (V-y)*kappa %.2e'%tuple(q) for q in P)
if __name__=='__main__':
    J=[(k2,N,b) for N in (500,1000) for k2 in (.1,.2,.3) for b in (0.,1.,2.)]
    with get_context('fork').Pool(8) as P,open('krace.log','w') as fh:
        for r in P.imap(job2,J): print(r,file=fh,flush=True)
