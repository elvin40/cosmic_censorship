"""Kasner identity J^2/I^3 = 9X/8 at the center, X = -p1p2p3 (reflection-symmetric classes only)."""
from pins import *
from kasker import obs
import json,glob
for g in ('D2h','D2','D3d','D4','D2d','D4h','D3'):
    S=Solver(Cub(10,g)); e=[]
    for l in open(f'runs/g_{g}.jsonl'):
        r=json.loads(l)
        if r.get('m2',1)<1e-3 and r['amp2']>1e-3:
            u=np.load(f"runs/sol/g_{g}_{r['seed']}.npy"); o=obs(S,u,np.array([[0,0,1e-6]])); X=center(S,u)[0]/16; e.append((abs(o[1]-9*X/8),r['m2'],r['seed'],X))
    e=np.array(e); print(g,'solutions',len(e),'X from %.4f to %.4f'%(e[:,3].min(),e[:,3].max()),'largest |J^2/I^3-9X/8|: %.1e'%e[:,0].max(),'(m2 there %.1e, seed %d); among m2<1e-5: %.1e (%d solutions)'%(e[e[:,0].argmax(),1],e[e[:,0].argmax(),2],e[e[:,1]<1e-5,0].max(),(e[:,1]<1e-5).sum()),flush=True)
