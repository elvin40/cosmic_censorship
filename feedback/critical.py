"""Bisection to the threshold of phi=p r^2 exp(-((r-1)/w)^2). Usage: critical.py N w R0 tol. Saves crit_*.npz after every round."""
import sys,numpy as np
from multiprocessing import Pool
from evo import *
N=int(sys.argv[1]);w,R0,tol=map(float,sys.argv[2:5]);o=Ops(N)
def run(p):
    out,L,_=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=tol); return p,out,L
if __name__=='__main__':
    a,b=0.05,0.8;rec=[];L=None
    with Pool(9) as P:
        for k in range(18):
            if b-a<2e-16: break
            res=P.map(run,list(np.linspace(a,b,11)[1:-1]),1); outs=[r[1] for r in res]
            i=next((j for j,q in enumerate(outs) if q!=-1),9)
            a,b=(a if i==0 else res[i-1][0]),(b if i==9 else res[i][0])
            for r in res: M=r[2][np.isfinite(r[2][:,2])]; rec.append((r[0],r[1],M[-1,0],M[-1,1],(M[:,1]*M[:,4]).min(),M[:,2].max()))
            if i<9: L=res[i][2]
            print(k,f'{a:.17g} {b-a:.2e}',outs,'u*~',L[-1,0],'steps',len(L)*20,'R end',L[-1,1],flush=True)
            np.savez(f'crit_{N}_{w}_{R0}.npz',a=a,b=b,rec=np.array(rec),L=L)
