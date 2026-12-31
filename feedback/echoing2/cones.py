"""Threshold solution: (b) pointwise sign cones in delta m; (c) sign changes of d_u m at fixed r (translation); (d) outcome of (1+eps)h from 12 phases, finite eps;
(e) distance to Christodoulou's 1991 trapping criterion; (f) test-field transport of a bump."""
import sys,os; sys.path[:0]=[os.path.abspath('../amplitude_cone')]
from ac import *; from t5 import bode,ZK
from multiprocessing import get_context
def dm(o,h,D):                                    # delta m (r_c=1) at fixed (u,r)
    b,g,gb=o.geo(h); db=o.B@D; dg=g[:,None]*(o.J@(2*(o.x*b)[:,None]*db)); dgb=o.A@dg; return -(o.x/2)[:,None]*(dgb/g[:,None]-(gb/g**2)[:,None]*dg)
nsc=lambda f:int(np.sum(np.diff(np.sign(f[np.abs(f)>1e-7*np.abs(f).max()]))!=0))
E_=lambda d:d/(1+d)**2*(np.log(1/(2*d))+5-d)
def crit91(o,h,fac):
    y=np.linspace(.02,1,400); g=o.geo(h); m=o.ev(o.x*fac/2*(1-g[2]/g[1]),y); r=y*fac; d=r[None]/r[:,None]-1; e=2*(m[None]-m[:,None])/r[None]; ok=(d>0)&(d<.5); q=np.where(ok,e/np.where(ok,E_(np.where(ok,d,.1)),1),0); i=np.unravel_index(q.argmax(),q.shape); return q.max(),r[i[0]],r[i[1]]
def out(a): B,s,e=a; return march(B,s[2]*(1+e),s[1],s[0],40.,store=0)[0]
if __name__=='__main__':
    print('translation: sign changes of d_u m|_r and of d_u h|_r inside C')
    for n in range(5):
        for M in (48,72): o=Ops(M); h,_=bode(ZK[n],o); v=hu_(o,h); q=dm(o,h,v[:,None])[:,0]; print('  n',n,M,nsc(q),nsc(v),'range of d_u m / max: %.3f %.3f'%(q.min()/abs(q).max(),q.max()/abs(q).max()))
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in 4.0+np.arange(12)*HE/12:
        s=''
        for M in (64,96): o=Ops(M); st=state(B,St,T,M); h=st[1]; q=dm(o,h,hu_(o,h)[:,None])[:,0]; s+=' | M %d: changes m %d h %d, range %.3f %.3f'%(M,nsc(q),nsc(hu_(o,h)),q.min()/abs(q).max(),q.max()/abs(q).max())
        c=state(B,St,T,96,1.4); print('  T %.2f'%T,s,'| 1991 criterion: max eta/E = %.3f for shell r/r_C %.2f..%.2f'%crit91(c[0].o,c[1],1.4),flush=True)
    print('bump test: delta m>=0 near C at start, image after half echo with reflection')
    for T in (4.29,4.57,4.86,5.43):
        for M in (96,128):
            K=kit(B,St,T,M); o,h=K['o'],K['h']; h1=-state(B,St,K['T']+HE,M)[1]; x=o.x; wd=.03; c=.93; F=np.exp(-((x-c)/wd)**2)*np.sign(np.interp(c,x,o.B@h))   # Phi=r dphi bump
            D=o.D@F; a=dm(o,h,D[:,None])[:,0]; q=dm(o,h1,(K['P']@D)[:,None])[:,0]; print('  T %.2f M %d start min %.4f max %.4f | image min %.4f max %.4f (x of extreme %.2f)'%(K['T'],M,a.min(),a.max(),q.min(),q.max(),x[abs(q).argmax()]),flush=True)
    print('outcome of (1+eps)h: rows=phase, eps =',EP:=[-.3,-.1,-1e-2,-1e-3,-1e-5,1e-5,1e-3,1e-2,.1,.3])
    with get_context('fork').Pool(8) as p:
        S0=[St[int(np.argmin([abs(-np.log(B.us-s[0])-T) for s in St]))] for T in 4.0+np.arange(12)*HE/12]; R=p.map(out,[(B,s,e) for s in S0 for e in EP],1)
        for i,s in enumerate(S0): print('  T %.2f'%(-np.log(B.us-s[0])),R[i*len(EP):(i+1)*len(EP)],flush=True)
