from load import *; import dss
for K in (32,48,64):
    s,u=load('sol/second_K%d.npz'%K)
    for nx in (176,224): p,v,R,con=check(s,u,nx); print('K',K,'nx',nx,'evolution equation rms %.1e max %.1e'%(np.sqrt(np.mean(R**2)),abs(R).max()),'mass flux rms %.1e max %.1e'%(np.sqrt(np.mean(con**2)),abs(con).max()),flush=True)
