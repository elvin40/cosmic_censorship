from dn import *
np.seterr(all='ignore')
for f in ('thr_two','second_K64'):
  for K,nt in ((8,48),(16,96)):
    for ym,oC in ((.12,10),(.25,14),(.4,14),(.4,20),(.5,20),(.5,28)):
        s=DN(K,nt,ymatch=ym,oC=oC); c,H,_=from_two(s,'sol/%s.npz'%f); U=np.r_[c,np.log(H)][:,None]; w1,w2=s.lines(c,H)
        rng=np.random.default_rng(0); d=np.exp(-.4*np.arange(K)); n=rng.standard_normal(2*K)*np.r_[d,d]; n*=np.linalg.norm(c)/np.linalg.norm(n)
        R,inf=s.res(np.c_[U,U+.03*np.r_[n,0][:,None]],w1,w2); print(f,K,nt,ym,oC,'w %.1f %.1f'%(w1,w2),'res exact %.1e, 3%% off %.1e'%tuple(np.linalg.norm(R,axis=0)),'last %.1e'%inf[0]['last'],flush=True)
