"""gap in u* against the distance to the end point: gap = K |c-c0|^nu ; nu = 1/lambda_3 expected"""
import json,numpy as np; from scipy.optimize import least_squares
def G(fs,N,lo,hi,key='c',s=1): return np.array(sorted({(d[key],abs(d['gap'])) for f in fs for d in map(json.loads,open(f)) if d['N']==N and lo<=d[key]<=hi}))
for nm,fs,N,lo,hi,sg,key in (('physical family',('gap2.jsonl','gap4.jsonl'),1500,1.76,1.8319,-1,'j'),('physical family, near',('gap3.jsonl','gap4.jsonl'),1500,1.829,1.8319,-1,'j'),('physical family, near',('gap6.jsonl','gap3.jsonl'),3000,1.829,1.8326,-1,'j'),('stage 1',('j3.jsonl','j1.jsonl'),1500,-.0016,.00001,-1,'c'),('stage 2',('s2a.jsonl','s2e.jsonl'),1500,-.08,.0415,-1,'c'),('stage 3',('s3e.jsonl','s3a.jsonl'),1500,.0066,.13,1,'c'),('stage 3',('s3f.jsonl',),3000,.0068,.13,1,'c')):
    A=G(fs,N,lo,hi,key); A=A[A[:,1]>0]; e=A[:,0].max() if sg<0 else A[:,0].min(); w=np.ptp(A[:,0])
    f=lambda p:np.log(A[:,1])-p[0]-p[1]*np.log(np.maximum(sg*(A[:,0]-e)+np.exp(p[2]),1e-300)); q=min((least_squares(f,[0,1,np.log(w*z)]) for z in (1e-3,1e-2,1e-1)),key=lambda q:q.cost); print(nm,N,'points',len(A),'end %.6f nu %.3f lambda_3 %.3f rms log error %.3f'%(e-sg*np.exp(q.x[2]),q.x[1],1/q.x[1],np.sqrt(np.mean(q.fun**2))))
from ev4 import pt
for a in ((1.94438,1.83217),(1.94480,1.8328),(1.9449,1.8330)): print(a,np.round(pt(*a),5))
