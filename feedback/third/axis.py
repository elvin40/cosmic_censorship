"""smallest singular value of the linear problem on the real axis and on Im z = pi/H. args file out n"""
import os
for k in ('OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ[k]='1'
from modesm import *; from multiprocessing import get_context; import json
f,out=sys.argv[1],sys.argv[2]; z=np.load(f); K=int(z['K']); s,u,t=mk_(f,K,rtol=1e-8); s.ptol=1e-5; H=u[-1]
def go(q): return q,smin(s,mat(s,u,complex(*q)))
if __name__=='__main__':
    done={tuple(json.loads(l)[0]) for l in open(out)} if os.path.exists(out) else set()
    Q=[(round(x,4),y) for y in (0.,round(np.pi/H,6)) for x in np.arange(.15,4.6,float(sys.argv[3]))]
    with get_context('fork').Pool(7) as P,open(out,'a') as o:
        for r in P.imap_unordered(go,[q for q in Q if q not in done]): o.write(json.dumps(r)+'\n'); o.flush()
