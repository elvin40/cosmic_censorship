"""Threshold solution at T0, plus eps*(b1+alpha b2)*max|h-h(0)|, b1,b2 smooth bumps with support strictly inside C. alpha: (i) from the left eigenvector (growing mode removed to first order), (ii) from bisection of the full nonlinear evolution. Saves runs. Usage: perturb.py N eps"""
import sys; sys.path[:0]=['../delay_direction','..']
from spectrum import *
import evo, time
TAG='200_0.35_3.0'; T0=4.0
def bump(r,a,b): z=(2*r-a-b)/(b-a); return np.where(abs(z)<1,np.maximum(1-z*z,0)**10,0.)    # C^9, support (a,b); resolved to 1e-9 at N=160
def setup(N):
    B=BG(TAG,128); S=march(B,B.h0*(1+B.a),B.R0,B.u0,T0+HE+.3,store=2)[1]
    i=int(np.argmin([abs(-np.log(B.us-s[0])-T0) for s in S])); u,R,h,_=S[i]; rc=float(B.rc(-np.log(B.us-u))); o=Ops(N); h=B.o.ev(h,o.x); return B,S,o,h,R,u,rc
SUP=((.35,.9),(.15,.6))                          # main bump, tuning bump (fractions of r_C)
def bs(r,rc): return [bump(r/rc,*q) for q in SUP]
def left(B,S,M=64):
    P,C,h,R,u,Tb=hmap(B,S,T0,M); w,V=np.linalg.eig(P.T); r=C.o.x*R; b1,b2=bs(r,float(B.rc(Tb))); out=[]
    for lam in (99.8,5.6): l=V[:,np.argmin(abs(w-lam))].real; out.append((l@b1,l@b2))
    return out
def go(q):
    o,h,R,u,rc,eps,al,store,tol=q; b1,b2=bs(o.x*R,rc); amp=np.ptp(h); return evo.evolve(o,h+eps*amp*(b1+al*b2),R,u=u,tol=tol,store=store,umax=1e9)
def tune(o,h,R,u,rc,eps,a0,P,tol):
    w=.005+3*abs(eps); a,b=a0-w,a0+w; oa=go((o,h,R,u,rc,eps,a,0,tol))[0]; ob=go((o,h,R,u,rc,eps,b,0,tol))[0]
    if oa*ob!=-1: return None,(oa,ob)
    if oa==1: a,b,oa,ob=b,a,ob,oa                      # start from the dispersing side: its outcome has no false entries
    while abs(b-a)>4e-16*max(1,abs(a)):
        g=np.linspace(a,b,14)[1:-1]; r=[x[0] for x in P.map(go,[(o,h,R,u,rc,eps,q,0,tol) for q in g],1)]; i=next((j for j,q in enumerate(r) if q!=oa),len(g)); a,b=(a if i==0 else g[i-1]),(b if i==len(g) else g[i])
        if len(set(g))<12: break
    return a,(oa,ob)
if __name__=='__main__':
    N=int(sys.argv[1]); tol=1e-8
    B,S,o,h,R,u,rc=setup(N); L=left(B,S); aL=-L[0][0]/L[0][1]; print('N',N,'T0 state: R/rc %.3f'%(R/rc),'overlaps (growing; time shift)',L,'alpha from left vector %.6f'%aL,flush=True)
    with Pool(12) as P:
        for eps in map(float,sys.argv[2:]):
            t=time.time(); a,sg=tune(o,h,R,u,rc,eps,aL,P,tol)
            if a is None: print('eps',eps,'no bracket',sg); continue
            r=go((o,h,R,u,rc,eps,a,10,tol)); np.savez(f'run_{N}_{eps}.npz',u=[s[0] for s in r[2]],R=[s[1] for s in r[2]],H=np.array([s[2] for s in r[2]]),alpha=a,aL=aL,outcome=r[0]); print('eps %g'%eps,'alpha* %.8f, minus linear %.3e, over eps %.3f'%(a,a-aL,(a-aL)/eps),'sides',sg,'stored',len(r[2]),'final R %.2e'%r[1][-1,1],'%.0fs'%(time.time()-t),flush=True)
