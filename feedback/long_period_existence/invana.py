"""Analysis of res/inv_*.npz. M[out,in]=largest response per unit sup of the residual (blocks: time window x radial band). Plain norm = max row sum. Best diagonal weight: min over d of max_i sum_j M_ij d_j/d_i = Perron root of M (Collatz-Wielandt)."""
import numpy as np,glob,sys
if __name__=='__main__':
    o=[]
    for nm in sys.argv[1:]:
        z=np.load('res/inv_%s.npz'%nm); G=z['G'].max(-1); NT,NB=G.shape[:2]; M=G.reshape(NT*NB,-1); H=float(z['H']); w,V=np.linalg.eig(M); i=w.real.argmax(); d=abs(V[:,i].real).reshape(NT,NB); d/=d.max(); r=w[i].real
        sm=np.exp(np.log(d).mean(0)); Dm=np.tile(sm,NT); wr=(M*Dm/Dm[:,None]).sum(1).max()
        # residual in band b (any time) -> response anywhere
        src=G.sum(2).max((0,1)); o.append((H,M.sum(1).max(),r,wr,abs(z['dH']).max((0,2)),src,M))
        print('solution',nm,'H %.3f | norm %.3e | best weight (time and place): %.3f | weight depending on the place only: %.3e'%(H,M.sum(1).max(),r,wr)); print('   response to a residual in band 0 (core) ... 6 (past cone):',' '.join('%.1e'%v for v in src)); print('   change of H per unit residual in the band:',' '.join('%.1e'%v for v in abs(z['dH']).max((0,2)))); print('   best weight d, rows = time windows after the minimum of rho_c:'); print('\n'.join('     '+' '.join('%.1e'%v for v in q) for q in d))
    for a,b in zip(o[:-1],o[1:]): print('H %.2f -> %.2f: growth exponent of the norm per unit H %.2f ; of dH/d(residual at the cone) %.2f ; of the best weighted norm %.3f'%(a[0],b[0],np.log(b[1]/a[1])/(b[0]-a[0]),np.log(b[4][-1]/a[4][-1])/(b[0]-a[0]),np.log(b[2]/a[2])/(b[0]-a[0])))
