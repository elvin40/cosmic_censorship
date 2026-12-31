from dn import *; import time
np.seterr(all='ignore'); np.set_printoptions(precision=4,suppress=True,linewidth=170)
f='second_K64'
for K,nt,ym in ((12,64,.12),(16,96,.12),(24,96,.12),(32,128,.12),(32,128,.06),(32,128,.25),(40,192,.12)):
    s=DN(K,nt,ymatch=ym); c,H,XC=from_two(s,'sol/%s.npz'%f); t0=time.time()
    L=s.march(c[:,None],np.array([H]),[40.],keep=True); w=np.array([q[0] for q in L]); Y=np.array([q[1][...,0] for q in L])
    ok=np.isfinite(Y).all((1,2)); print(K,nt,'finite to w',w[ok].max(),'max mu',np.nanmax(1-Y[ok][:,4]/Y[ok][:,3]),'X range at',[ (round(w[i],1),Y[i,0].min().round(3),Y[i,0].max().round(3)) for i in np.searchsorted(w[ok],[1,2,4,8,12,16,20,30]) if i<ok.sum()])
    if ok.all():
        w1,w2=s.lines(c,H); R,inf=s.res(np.r_[c,np.log(H)][:,None],w1,w2); print('  ',w1,w2,'res',np.linalg.norm(R),inf[0]['am'],inf[0]['y1'],inf[0]['last'],'time',time.time()-t0,flush=True)
