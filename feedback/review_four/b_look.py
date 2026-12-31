"""Look at the lowest G data: G, L0, L on the cone, S0/(v-y), overlap of d with h. args: file"""
import sys;import b_deep as BD,b_attack as A
from b_attack import *
for p in sys.argv[1:]:
    b,m,f,sd=p.split('/')[-1][:-4].split('_');c=np.load(p)
    if b in('deep','ramp'): A.mgrid=BD.mg;A.fun=BD.fn
    else:
        import importlib;importlib.reload(A)
    for N in (481,961):
        v,vp=A.mgrid(b,N);h,d=A.fun(b,c,v);h=np.asarray(h)-h[0];d=np.asarray(d)-d[0];h=h/abs(h).max();d=d/abs(d).max();r=A.val(c,b,m,float(f),N,1);s=thr(v,vp,h,1e-3 if float(f)<.9 else 1e-4)*float(f);h=s*h
        KK,SS,Kc,_=run(v,vp,ser(h,s*.3*d,0*h));KH,HH,_,_=run(v,vp,h[None],False,True,True);i=int(np.searchsorted(v[::2],r[1]-1e-15));j=int(np.searchsorted(v,r[2]-1e-15));S0,S1,S2=SS[i,:,j];G=1-S1**2/4/S0/S2
        def L(h,l,x): rr=np.r_[0,np.cumsum((l[1:]+l[:-1])/2*np.diff(x))];ph=np.r_[h[0],np.cumsum((l[1:]*h[1:]+l[:-1]*h[:-1])/2*np.diff(x))/rr[1:]];t=h-ph;return np.r_[0,np.cumsum((t[1:]**2/rr[1:]+np.r_[0,t[1:-1]**2/rr[1:-1]])/2*np.diff(rr))]
        L0=L(h,1+0*h,v);k=slice(2*i,N);Ly=L(HH[i,0,k],np.exp(-KH[i,0,k]),v[k]);print(p,N,'min %.4g at (%.4g,%.4g) | G %.3e L0(v) %.3f L(y,v) %.4f S/(v-y) %.4f S2/S %.3g K(v,v) max %.3f'%(*r,G,L0[j],Ly[j-2*i],S0/(v[j]-v[2*i]),S2/S0,np.nanmax(Kc[0])),'L0(1) %.3f'%L0[-1])
