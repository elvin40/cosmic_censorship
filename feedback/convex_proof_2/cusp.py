"""Threshold amplitude s*(b) of h2 + b e, h2 = second echoing datum (cone tau, x=v/v_C, smooth extension to R=2), three directions e. Convexity of the dispersing set needs S2=[1/s*(b)+1/s*(-b)-2/s*(0)]>=0 (1/s* = gauge of the set), and the prediction is S2 ~ C|b|^(2.8774/1.7614=1.634), C>=0.
Control: the same for the first echoing solution's threshold datum 'control' (S2 ~ b^2)."""
from near2 import *
from multiprocessing import get_context
E={'cos3':lambda v:np.cos(3*v),'bump.3':lambda v:np.exp(-((v-.3)/.1)**2),'bump.8':lambda v:np.exp(-((v-.8)/.08)**2)}
bs=10.**-np.arange(1.5,5.1,.5)
def job(a):
    nm,en,N=a
    if nm[:4]=='echo': f=echo(int(nm[4]));R,c=2.,1.
    else: R,f=EL.L()[nm];c=2.3006
    v=dn.grid(R,N,c,2e-3,.75) if nm[:4]!='echo' else dn.grid(R,N,c,2e-3,.75);h=f(v+1e-300);e=E[en](v);T=lambda b:1/EL.thr(v,h+b*e,1e-14)
    t0=T(0.);return a,1/t0,[(T(b),T(-b),T(b)+T(-b)-2*t0) for b in bs]
if __name__=='__main__':
    L=[(n,e,N) for N in (401,801,1601) for n in ('echo0','echo2','control') for e in E]
    with get_context('fork').Pool(4) as P:
        for a,s0,o in P.imap(job,L):
            S=np.array([x[2] for x in o]);sl=np.diff(np.log(np.abs(S)))/np.diff(np.log(bs));print(*a,'s*(0)=%.6f'%s0,'S2:',' '.join('%.2e'%x for x in S),'| local exponents',' '.join('%.2f'%x for x in sl),flush=True)
