"""solution 4 in dn.py: polish the seeds with finer grids. args: seed-file key"""
from dn import *; import sys,json; from refine3 import pad
np.seterr(all='ignore'); f,sd=sys.argv[1],int(sys.argv[2]); r=[r for r in map(json.loads,open(f)) if r['sd']==sd][0]; u=np.array(r['u'])
for K,nt,ym,oC,cfl in ((12,96,.45,20,1.),(16,128,.45,20,1.),(20,160,.45,24,1.),(24,192,.45,24,.8)):
    s=DN(K,nt,ymatch=ym,oC=oC,cfl=cfl); u,tr,st=s.newton(pad(u,K)[:-1],np.exp(u[-1]),it=14); q=tr[-1]; amp=np.hypot(u[:K],u[K:-1]); print(sys.argv[2],K,nt,st,'res %.1e P %.6f a %.7f'%q[:3],'tail',(amp[-3:]/amp[0]).round(7),[float('%.1e'%x[0]) for x in tr],flush=True); np.savez('sol/p4_%s_%d_K%d.npz'%(os.path.basename(f)[0],sd,K),u=u,K=K,nt=nt)
