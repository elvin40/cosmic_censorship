import sys;XS=sys.argv[1:];sys.argv=['x','0','0','1'];import far
from far import *
N=1601;D=1e4;v,vp=mk(N,VC+3*D,1e-3,.25,.7);q=v[::2];sc=corew(v,vp);J=[int(np.argmin(abs(q-VC-z))) for z in (3,10,100,1e3,1e4)];ms=np.arange(4.5,8.6,.5)
def P(x):
    g=two(v,x,x,30,D);o=[]
    for m in ms:
        e=10**-m;A,E,C,T,l,n=go(v,vp,np.vstack([sc*(1-e)*f0(v)+g,sc*f0(v)]));K=Klog(E,vp[::2]);o.append(K[1][J]*e**(1-2*g_)*(q[J]-VC)**2)
    return np.array(o).T,g[::2][J]
for x in map(float,XS):
    a,c=P(x);b,_=P(-x)
    for i in (1,2,3,4): print(x,'c %.2f even'%c[i],((a+b)[i]/2)[::2],'odd',((a-b)[i]/2)[::2],flush=True)
