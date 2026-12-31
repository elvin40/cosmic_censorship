"""refine hits of search.py. args: file seeds(comma) tag"""
from dn import *; from multiprocessing import get_context; import sys,json,time
np.seterr(all='ignore')
def pad(u,K): k=(len(u)-1)//2; m=min(k,K); w=np.zeros(2*K+1); w[:m]=u[:m]; w[K:K+m]=u[k:k+m]; w[-1]=u[-1]; return w
def go(r):
    u=np.array(r['u']); out=[]
    for K,nt,ym,oC in ((12,64,.33,18),(16,96,.33,18),(24,128,.33,20),(32,160,.33,20)):
        s=DN(K,nt,ymatch=ym,oC=oC); t=time.time()
        try: u,tr,st=s.newton(pad(u,K)[:-1],np.exp(u[-1]),it=15)
        except FloatingPointError: print(r['sd'],K,'nocone',flush=True); return
        q=tr[-1]; e=q[2]/(1-q[2]); amp=np.hypot(u[:K],u[K:-1]); print(r['sd'],K,nt,st,'res %.1e c %.1e P %.6f a %.7f tail %.1e it %d %.0fs'%(q[0],q[0]/ym**e/np.linalg.norm(u[:-1]),q[1],q[2],amp[-2:].max()/amp[0],len(tr),time.time()-t),[float('%.1e'%x[0]) for x in tr],flush=True); np.savez('sol/%s_%d_K%d.npz'%(sys.argv[3],r['sd'],K),u=u,K=K,nt=nt)
if __name__=='__main__':
    L={}; [L.__setitem__(r['sd'],r) for r in map(json.loads,open(sys.argv[1]))]
    with get_context('fork').Pool(6) as P: P.map(go,[L[int(i)] for i in sys.argv[2].split(',')],chunksize=1)
