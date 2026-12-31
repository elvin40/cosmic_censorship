from opt3 import *
np.set_printoptions(precision=3,suppress=True,linewidth=220)
import sys
D=float(sys.argv[4]);x=float(sys.argv[5])
for N in map(int,sys.argv[6].split(',')):
    v,vp=mk(N,VC+3*D,1e-3,.3,.65);q=v[::2];sc=corew(v,vp);g=ramp(v,x,.3,D);J=[int(np.argmin(abs(q-VC-z*D))) for z in (.001,.01,.1,1.)];o=[]
    ms=np.arange(4.5,10.01,.5)
    for m in ms:
        e=10**-m;A,E,C,T,l,n=go(v,vp,np.vstack([sc*(1-e)*f0(v)+g,sc*f0(v)]));K=Klog(E,vp[::2]);o.append(K[1][J]*e**(1-2*g_)*(q[J]-VC)**2)
    print(N,'z',q[J]-VC,'c',g[::2][J]);print(np.array(o).T,flush=True)
