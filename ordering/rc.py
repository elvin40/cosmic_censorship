"""Critical ray R_c (rays R'<R_c arrive at a regular center, R'>R_c become trapped) for ordered convex pairs h1<=h2: is R_c monotone?"""
import numpy as np, json, os
from shells import run,bis,ops
N=48;o=ops(N);rng=np.random.default_rng(3);out=[]
def Rc(c,n=15): return bis(lambda R:run(sum(c[k]*(o.x*R)**(k+1) for k in range(len(c))),R,N,.9,1e-2)[0],0,2.,n)
for t in range(14):
    a=rng.exponential(1,4)*rng.choice([.5,2]);e=rng.choice([.03,.3]);d=rng.exponential(1,4)*e*(rng.random(4)<.5)
    x,y=Rc(a),Rc(a+d);out.append(dict(a=a.tolist(),d=d.tolist(),Rc1=x,Rc2=y));json.dump(out,open('rc.json','w'),indent=0);print(np.round(a,3),np.round(d,3),x,y,'ok' if y<=x+1e-4 else 'VIOLATED',flush=True)
