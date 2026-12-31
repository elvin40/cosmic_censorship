"""smallest singular value of the FULL linear system (4 equations) and of the square one (3 equations) on a grid in z. A true mode needs both small. args: file out re0 re1 dre nim"""
import os
for k in ('OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'): os.environ[k]='1'
from modesm import *; from multiprocessing import get_context; import json
f,out=sys.argv[1],sys.argv[2]; K=int(np.load(f)['K']); s,u,t=mk_(f,K,rtol=1e-8); s.ptol=1e-5; H=u[-1]
def go(q): M=mat(s,u,complex(*q)); return q,float(smin(s,M)),float(np.linalg.svd(square(s,M),compute_uv=False)[-1])
if __name__=='__main__':
    done={tuple(json.loads(l)[0]) for l in open(out)} if os.path.exists(out) else set(); r0,r1,dr=map(float,sys.argv[3:6]); m=int(sys.argv[6])
    y0,y1=(float(v) for v in sys.argv[7:9]) if len(sys.argv)>7 else (0,1); Q=[(round(x,4),round(y,5)) for x in np.arange(r0,r1+1e-9,dr) for y in np.linspace(y0*np.pi/H,y1*np.pi/H,m)]
    with get_context('fork').Pool(8) as P,open(out,'a') as o:
        for r in P.imap_unordered(go,[q for q in Q if q not in done]): o.write(json.dumps(r)+'\n'); o.flush()
