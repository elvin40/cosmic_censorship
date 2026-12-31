"""Re-solve the null forms of the sg cells that failed in <cert>.ver.json, with more s nodes; the weights stay the same. usage: fixcells.py cert.npz ns"""
from axcert import *
import json
f=sys.argv[1]; d=json.load(open(f+'.ver.json')); bad=sorted({x[0] for c in d['cells'] for x in c[4]}|{x[0] for x in d['boundary'][1]}); z=dict(np.load(f)); w=list(z['w']); K=z['k'].copy(); nc=len(K); dw=w[0].shape[0]-1
for i in bad:
    best=-9
    for dk in (14,13,12): 
        th,_,k,_d=problem(int(z['L0']),int(z['kap']),[2*np.pi*i/nc,2*np.pi*(i+1)/nc],float(z['p0']),wfix=w,one=bool(z['one']),nh=int(z['nh']),dw=dw,dk=dk,ns=int(sys.argv[2]),shared=True)
        if k is not None and th>best: best=th; K[i]=np.r_[k[0][:-1],np.zeros((14-dk)*10),k[0][-1]]
    print(i,best,flush=True); assert best>0
z['k']=K; np.savez(f,**z)
