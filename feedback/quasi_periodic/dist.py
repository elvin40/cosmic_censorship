"""distance of the end state of a torus run to the orbit of a stored solution (relative to the size of the orbit). usage: dist.py tag state"""
import sys; sys.dont_write_bytecode=True; import tori as t, numpy as np
z=np.load(t.D+'/data/%s.npz'%sys.argv[1]); at,P,_=t.load(sys.argv[2]); O=np.vstack([at(p) for p in np.array_split(np.arange(4000)/4000,20)]); X=z['X']; d=[]; ph=[]
for j in range(len(X)): e=np.linalg.norm(O-X[j,0],axis=1); d.append(e.min()/np.linalg.norm(O-O.mean(0),axis=1).mean()); ph.append(e.argmin()/4000)
print(sys.argv[1],'distance to',sys.argv[2],np.round(d,5),'phase on the orbit',np.round(ph,4),'P',z['q'][0],'against',P)
