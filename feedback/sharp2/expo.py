"""Exponent of lambda=exp(-K) on the critical ray V and on the ray of largest K, as s->s*: mean slope of K against log(1/eps) over whole half echoes (4.606 in log eps). Theory: <a>/lambda = 0.1444."""
import sys;from lines2 import *
for k in ('control','pair'):
  for N in (800,1600):
    R,f=EL.L()[k];v=np.linspace(0,R,801)
    for it in range(5):
        h=f(v+1e-300);t=EL.thr(v,h,1e-15);Kc=dn.run(v,h*t)[2];c=v[np.nanargmax(Kc)];v=dn.grid(R,N,c,10.**-(2+.5*it),.8)
    h=f(v+1e-300);t=EL.thr(v,h,1e-15);j=int(np.argmin(abs(v-c)));P=4.6067;x=np.log(100)+P*np.arange(0,5.01,.125);A=[];B=[]
    for q in x:
        K=dn.run(v,h*t*(1-np.exp(-q)))[2];A.append(K[j]);B.append(np.nanmax(K))
    A,B=np.array(A),np.array(B);w=8;print(k,N,'per half echo, slope on ray V:',((A[w::w]-A[:-w:w])/P).round(3),'max ray:',((B[w::w]-B[:-w:w])/P).round(3),'local slope range (first 3 half echoes) %.3f..%.3f'%((np.diff(A)/np.diff(x))[:24].min(),(np.diff(A)/np.diff(x))[:24].max()),flush=True)
