"""integration check of an optimized four-dimensional system: multipliers at eps=0 and 1, laws L1, L3, L4, law 6, positivity off the grid, cH off the grid. usage: file.npz ... (N4, RICH as in the run)"""
import sys; fs=sys.argv[1:]; sys.argv=sys.argv[:1]; from q1_opt import *; from model4 import interp,rates,fm; from scipy.linalg import eigh; import model4 as M4
for fn in fs:
    p=np.load(fn)['p']; r=system(p); a,th,J,ph,ze,q=r['bg']; w1,M1=rates(r,1.); w0,M0=rates(r,0.); full=lambda y,x,i=0:np.r_[y[i],x[i]]
    e0=abs(M0@full(ph,r['h'])+full(ph,r['h'])).max(); e1=abs(M1@full(-ze,r['hp'])+full(-ze,r['hp'])).max(); s=full(th-ze,r['ch']); e2=abs(M1@s/np.exp((1-r['kap'])*H)+s).max(); b1=np.einsum('ni,nij,nj->n',r['h'],r['b'],r['hp']); e6=abs(b1-d(q)+2*d(np.log(1+a))).max()
    print(os.path.basename(fn),report(r)); print('   rates eps=0:',fm(w0),'| eps=1:',fm(w1)); f0,f1,fd=interp(r['P0']),interp(r['b']),interp(d(r['P0'])); t=np.linspace(0,H,1501)
    print('   defects: phi %.0e phase %.0e shift %.0e law6 %.0e | off grid: min P0 %.3g, max b %.1e, cH %.3f; q_h/(2log(1+a)) in [%.3f,%.3f]'%(e0,e1,e2,e6,min(np.linalg.eigvalsh(f0(z))[0] for z in t),max(np.linalg.eigvalsh(f1(z))[-1] for z in t),H*max(abs(eigh(fd(z),f0(z),eigvals_only=True)).max() for z in t),(r['cq']/2).min(),(r['cq']/2).max()),flush=True)
