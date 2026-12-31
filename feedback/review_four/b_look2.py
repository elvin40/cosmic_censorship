"""Lowest G data in absolute terms: G, H (strength of causal past), G/H, and the exact midpoint gap of sqrt S along +-d at three step sizes"""
import sys,importlib;import b_deep as BD,b_attack as A
from b_attack import *
mgd,fnd=BD.mg,BD.fn
for p in sys.argv[1:]:
    b,m,f,sd=p.split('/')[-1][:-4].split('_');c=np.load(p)
    if b in('deep','ramp'): A.mgrid,A.fun=mgd,fnd
    else: importlib.reload(A)
    for N in (481,961):
        v,vp=A.mgrid(b,N);r=A.val(c,b,m,float(f),N,1);h,d=A.fun(b,c,v);h=np.asarray(h)-h[0];d=np.asarray(d)-d[0];h=h/abs(h).max();d=d/abs(d).max();s=thr(v,vp,h,1e-3 if float(f)<.9 else 1e-4)*float(f);h=s*h;d=.3*s*d
        KK,SS,Kc,_=run(v,vp,ser(h,d,0*h));i=int(np.searchsorted(v[::2],r[1]-1e-15));j=int(np.searchsorted(v,r[2]-1e-15));S0,S1,S2=SS[i,:,j];G=1-S1**2/4/S0/S2;H=np.nanmax(Kc[0,:2*i+1])+S0/(v[j]-v[2*i]);o=[]
        a=S1/S0/2 # subtract the part along the radial direction of sqrt S? no: plain gap
        for e in (1.,.3): P,Q=[run(v,vp,(h+q*d)[None])[1][i,0,j] for q in (e,-e)];o.append((np.sqrt(P)+np.sqrt(Q)-2*np.sqrt(S0))/np.sqrt(S0)/e/e)
        x=(S2-S1**2/4/S0)/S0;print(p,N,'(y,v)=(%.4g,%.4g) G %.3e H %.3e G/H %.3g | second derivative of sqrt S over sqrt S: %.4e, from finite steps:'%(r[1],r[2],G,H,G/H,x),['%.4e'%q for q in o],flush=True)
