"""Return map of the peak mass ratio per half echo, from runs at p* +- dp. Usage: returnmap.py tag"""
import sys,json,numpy as np
from multiprocessing import Pool
from evo import *
tag=sys.argv[1];N,w,R0=tag.split('_');N=int(N);w=float(w);R0=float(R0);o=Ops(N);ps=float(np.load(f'crit_{tag}.npz')['a'])
def run(p):
    out,L,_=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=1e-6,mumax=0.97);m=L[:,2]
    i=[j for j in range(1,len(m)-1) if m[j]>m[j-1] and m[j]>=m[j+1]]
    pk=[m[j]-(m[j+1]-m[j-1])**2/(8*(m[j+1]-2*m[j]+m[j-1])) for j in i]      # parabolic peak
    return p-ps,out,pk
if __name__=='__main__':
    dps=np.concatenate([s*10**np.arange(-3.,-13.1,-0.25) for s in (1,-1)])
    with Pool(9) as P: R=P.map(run,list(ps+dps),2)
    pairs=[]
    for d,out,pk in R:
        pk=pk[3:]                                    # drop the approach to the threshold solution
        pairs+= [(pk[i],pk[i+1],d) for i in range(len(pk)-1)]
        if out==1 and len(pk): pairs.append((pk[-1],1.0,d))   # next peak does not exist: trapped
    a=np.array(pairs);a=a[np.argsort(a[:,0])];json.dump(a.tolist(),open(f'returnmap_{tag}.json','w'))
    print('pairs',len(a));e=np.linspace(0.30,0.80,26)
    print('peak n (bin)  count  peak n+1: median  min  max')
    for lo,hi in zip(e[:-1],e[1:]):
        m=(a[:,0]>=lo)&(a[:,0]<hi)
        if m.any(): print('%.2f-%.2f %3d  %.4f %.4f %.4f'%(lo,hi,m.sum(),np.median(a[m,1]),a[m,1].min(),a[m,1].max()))
