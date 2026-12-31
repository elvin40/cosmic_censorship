"""Test-field flow P0 (metric perturbation switched off) over one half echo with reflection.
(1) spectrum on smooth functions; (2) left vector l of the multiplier 1 (right vector = h itself), normalized l(h)=1;
(3) s = l(M h): self-amplification of the amplitude per unit t, M = metric response in the ray gauge;
(4) sign of the density d(y) defined by l(S[eta]) = int d(y) eta(y) dy, eta = delta m aspect (gamdot=-gam int_x^1 eta/y)."""
import sys,os; sys.path[:0]=[os.path.abspath('../amplitude_cone')]
from ac import *; from t5 import bode,ZK
def Smat(o,f,h):                                  # eta (nodes, eta(0)=0) -> source S
    x=o.x; xi=np.where(x>0,1/np.where(x>0,x,1),0); q=np.diag(xi); 
    # int_x^1 eta/y dy with eta=y*e: use e=eta/y as unknown
    G=-f['gam'][:,None]*(np.ones((o.N,1))@o.J[-1:]-o.J); return (o.D@h)[:,None]*G+f['th'][:,None]*(o.D@G)   # acts on e=eta/y
def dens(o,l,f,h,ny=400):
    """density in e at y: exact quadrature. l as functional on node values; use delta-like e by dual basis: d(y)=sum_n T_n-dual... evaluate on narrow bumps"""
    A=l@Smat(o,f,h); y=np.linspace(.02,.98,49); w=.05; out=[]
    for c in y:
        e=np.exp(-((o.x-c)/w)**2); out.append(A@e/(w*np.sqrt(np.pi)))
    return y,np.array(out)
def report(nm,o,P0,h):
    T,M,S,f=ops(o,h); w,V=np.linalg.eig(P0); W=np.linalg.inv(V); i=np.argmin(abs(w-1)); l=np.real(W[i]/(W[i]@h)); k=np.argsort(-abs(w)); 
    y,d=dens(o,l,f,h); g=l@S; print(nm,'| P0 multipliers',np.round(w[k][:6],3),'| |l(1)| %.1e | s=l(S) %+.3f | l(v) %+.3f | density/max: min %+.3f at y=%.2f, neg. part/pos. part %.3f'%(abs(l.sum())/abs(l).sum(),g,l@hu_(o,h),d.min()/abs(d).max(),y[d.argmin()],-d[d<0].sum()/d[d>0].sum()),flush=True); return l,g,y,d
if __name__=='__main__':
    for n in range(5):
        for M in (32,48):
            o=Ops(M); h,_=bode(ZK[n],o); h=h-h.mean(); T,Mm,S,f=ops(o,h); 
            Q=T.copy(); w,V=np.linalg.eig(Q); 
            # on self-similar interiors h_t is constant: h and 1 span a Jordan block of rate 0; work modulo constants with functions f-f(1)
            E=np.eye(M)-np.outer(np.ones(M),np.eye(M)[-1]); Tq=(E@T@E)[:-1,:-1]; hq=(h-h[-1])[:-1]; w,V=np.linalg.eig(Tq); W=np.linalg.inv(V); i=np.argmin(abs(w)); lq=np.real(W[i]/(W[i]@hq)); l=np.r_[lq,-lq.sum()]; k=np.argsort(-w.real)
            y,d=dens(o,l,f,h); print('n %d M %d | test-field rates'%(n,M),np.round(w[k][:5],3),'| s %+.3f l(v) %+.3f | density min/max %+.3f at y=%.2f neg/pos %.3f'%(l@S,l@hu_(o,h),d.min()/abs(d).max(),y[d.argmin()],-d[d<0].sum()/d[d>0].sum()),flush=True)
    for tag,T0 in ((TAGS[0],4.0),):
        B,St=bgrun(tag,128,Tend=7.8)
        for M in (48,64):
            sm=[]
            for j in range(6):
                P,C,h,R,u,Tb=hmap(B,St,T0+j*HE/6,M,eps=(0,1,0)); r=report('T %.2f M %d'%(Tb,M),C.o,P,h); sm.append(r[1])
            print('mean s over phases (unit t)',np.mean(sm))
