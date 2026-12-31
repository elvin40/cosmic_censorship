"""Check of the dust theorem: for complex sigma, Z=S/sigma and w/sigma stay in 0<=arg<=pi-arg(sigma)."""
import numpy as np
g=np.random.default_rng(1);bad=0;mn=9
for t in range(300):
    s=np.exp(g.uniform(-1,4))*np.exp(1j*g.uniform(.05,3.09));a=np.exp(g.uniform(-4,0));ks=g.uniform(0,1,4);am=np.exp(2*g.normal(size=4));A=lambda v:float(np.dot(am,v>ks));Z=0j;N=20000;f=lambda v,Z:A(v)/(v+a-s*Z)
    for i in range(0,N):
        v=i/N;k=f(v,Z);Z+=f(v+.5/N,Z+.5/N*k)/N
        if i%200==0 and Z!=0:
            for q in (Z,f(v+1/N,Z)): m=min(np.angle(q),np.pi-np.angle(s)-np.angle(q));mn=min(mn,m);bad+=m<-1e-6
print('violations',bad,'smallest angular margin %.2e'%mn)
