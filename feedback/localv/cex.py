"""The counterexample to (V), rounded parameters, three grids, all rays arriving; (V) and (V1) and sqrt(S)."""
from gauss import *;from lines2 import meas
P=dict(x=.9,B=1.,s=.22,db=-35.,eps=6e-27,A=1.7e-5,c=.0067);Q=dict(P,db=-87.,eps=4e-59)
if __name__=='__main__':
    for nm,p in (('P',P),('Q',Q)):
        print(nm,p,'first cone, 1201 and 4801 points:',first_(p),first_(p,4801))
        for N in (601,1201,2401):
            v,vp,Ar,E,C,ok=evolve(p,N);w,S=fields(Ar[:,0],vp);rel,G,Gn=quant(w,S,v);y=v[::2];K=Klog(E,vp[::2])[0]
            i=np.arange(0,N,2)[:,None];dv=v[None]-v[i]
            with np.errstate(all='ignore'):
                V1=S[:,0]*w[:,2]+w[:,0]*S[:,2]-S[:,1]*w[:,1];V1r=np.where(np.arange(N)[None]>=i+8,V1/(abs(S[:,0]*w[:,2])+abs(w[:,0]*S[:,2])+abs(S[:,1]*w[:,1])),np.nan)
            print(' N',N,'all arrive',ok,'max|c| %.1e'%np.nanmax(C[:,8]),'sup mu %.4f'%np.nanmax(C[:,4]),'max K arrival %.4f'%K[:-2].max(),'min (V) rel %.5f'%np.nanmin(rel),'labels with (V)<0: %.3f'%(np.nanmean(rel<0)),'min (V1) rel %.4f'%np.nanmin(V1r),'min Gn %.4f'%np.nanmin(Gn))
            for q in (1,1e2,1e4,1e6): a=np.argmin(abs(y-q*p['eps']));print('    y/eps %.3g'%(y[a]/p['eps']),'v=1: (V) rel %.5f'%rel[a,-1],'(V1) rel %.4f'%V1r[a,-1],'G %.4f'%G[a,-1],flush=True)
