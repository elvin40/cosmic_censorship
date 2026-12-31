from gauss import *
import itertools
for (x,al),Bm in itertools.product(((.9,60),(.95,150)),(1.1,1.3,1.6)):
    f,p=best(x,al,Bm,c=np.exp(-4.5));print('first cone rel %.5f'%f,{k:float('%.5g'%t) for k,t in p.items()},flush=True)
    for N in (601,):
        v,vp,Ar,E,C,ok=evolve(p,N);w,S=fields(Ar[:,0],vp);rel,G,Gn=quant(w,S,v);k=np.unravel_index(np.nanargmin(rel),rel.shape)
        print('  N',N,'arrive',ok,'max|c| %.1e'%np.nanmax(C[:,8]),'max mu %.3f'%np.nanmax(C[:,4]),'min rel %.5f'%np.nanmin(rel),'at y/eps %.2g'%(v[2*k[0]]/p['eps']),'v %.3g'%v[k[1]],'min Gn %.5f'%np.nanmin(Gn),flush=True)
