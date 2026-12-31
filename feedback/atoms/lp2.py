"""lp.py has the trivial solution G=r (nu+G_y=0). Nontrivial version: maximize kappa with D[nu+G_y] >= kappa*D[-r] at all labels, -G convex, G(0) convex. kappa=0 is trivial. Training sets of growing size, test on the remaining pairs. If kappa -> 0 as pairs are added, no local storage function in this span."""
from lp import *
if __name__=='__main__':
    with get_context('fork').Pool(4) as p: R=[q for q in p.map(job,range(360)) if q]
    n=R[0][1].shape[0];print('pairs',len(R))
    def rows(R,mode):
        A=[];b=[];k=[]
        for nu,Gy,G,G0 in R:
            s=np.abs(nu).max();e=1e-9;A.append(Gy.T/s);b.append(nu/s);k.append(-G[0]*0+(-G[0])/s)   # G[0] = r*1
            if mode: A+=[-G.T/s,G0.T/s];b+=[0*G[0],0*G0[0]];k+=[0*G[0],0*G0[0]]
        return np.concatenate(A),np.concatenate(b),np.concatenate(k)
    g=np.random.default_rng(0);R=[R[i] for i in g.permutation(len(R))]
    for mode in (0,1):
        for h in (20,60,120,240):
            A,b,k=rows(R[:h],mode);T,tb,tk=rows(R[-100:],mode);q=linprog(np.r_[np.zeros(n),-1],A_ub=np.c_[-A,k],b_ub=b+1e-8,bounds=[(-30,30)]*n+[(0,50)],method='highs')
            if q.x is None: print(mode,h,q.message);continue
            a=q.x[:n];e=T@a+tb-q.x[-1]*tk;e0=T@a+tb;print('mode',mode,'train pairs',h,'kappa %.4f'%q.x[-1],'test: worst %.2e, share below -1e-6 %.4f; same with kappa=0: %.2e, %.4f'%(-e.min(),(e<-1e-6).mean(),-e0.min(),(e0<-1e-6).mean()),flush=True)
