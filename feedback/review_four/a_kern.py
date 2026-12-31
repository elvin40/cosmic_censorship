"""W=1-e^{-K}: a^3 b coefficient for (i) ramps 2,7 of CONVEX_PROOF_2 8.2, (ii) the two tanh profiles of ATOMS 7.3 at v=0.29"""
from s4 import *
step=lambda x,k:np.clip((x-k/8)*8,0,1);T=lambda c:(lambda x:.5*np.tanh((x-c)/.03))
for n,R,f,g in (('ramps',1.,lambda x:step(x,2),lambda x:step(x,7)),('tanh',.29,T(.0809),T(.28))):
    for N in (201,401,801):
        v,vp=lin(R,N);q=np.array([.2,.3,.4,.5]);z=[]
        for A in q: r=run(v,vp,ser(A*f(v),g(v)),False,False)[2][:,-1];z.append(np.exp(-r[0])*r[1])
        print(n,N,'W: coefficient of a^3 b %.5e'%np.linalg.solve(np.array([[A,A**3,A**5,A**7] for A in q]),z)[1],flush=True)
