"""ANALYTIC 7.3 with s4 and with s_y measured directly (threshold of the domain [0,y]) and not through a radius of convergence. ANALYTIC 7.1: two naked amplitudes on one line."""
from s4 import *
def G(r,c,w): a=np.exp(-((r-c)/w)**2);b=np.exp(-((r+c)/w)**2);return a+b-2*r/w**2*((r-c)*a+(r+c)*b)
for n,R,f,c in (('pulse',4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2),3.070084),('pair',5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2),4.198733)):
    for N in (801,1601):
        v,vp=sinhgrid(R,N,c,3e-2,.75);h=f(v);s0=thr(v,vp,h,1e-15);KK,SS,Kc,q=run(v,vp,ser(s0*(1-1e-13)*h,s0*h));print(n,N,'s0 %.12f'%s0,flush=True)
        for d in 10.**-np.arange(.3,1.55,.1):
            i=2*int(np.argmin(abs(c-v[::2]-d)));sy=thr(v[:i+1],vp[:i+1],h[:i+1],1e-15)/s0-1;k=KK[i//2,1,i+1:];j=int(np.nanargmax(k));print('  V-y %.4f s_y-s0 %.3e P %.3f at (V\'-y)/(V-y) %.2f; E form (s1-1)/(s_y-1) %.1e'%(c-v[i],sy,k[j]*sy,(v[i+1+j]-v[i])/(c-v[i]),((-np.expm1(-KK[i//2,0,i+1:].max()))**-.5-1)/sy if 0 else (((1-np.exp(-np.nanmax(KK[i//2,0,i+1:])))**-.5)-1)/sy),flush=True)
for N in (1201,2401):
    v,vp=lin(6.5,N);m=int(np.searchsorted(v,2.9));hi,ho=G(v,1,.3),G(v,5,.4);ti=thr(v[:m],vp[:m],hi[:m]);to=thr(v,vp,ho)
    for q in (1.08,):
        h=ti*hi+q*to*ho;b=thr(v[:m],vp[:m],h[:m],1e-11);s=thr(v,vp,h,1e-8);o=[]
        for x in (-1e-2,-1e-4,-1e-6,-1e-8,1e-8,1e-6,1e-4):
            KK,SS,Kc,z=run(v,vp,b*(1+x)*h[None]);i=min(z,int(2.12/6.5*(N-1)));i-=i%2;o.append('eps %.0e: first failing cone y=%.3f, max K on rays v>2.9 at cone %.2f: %.3f'%(x,v[z],v[i],np.nanmax(KK[i//2,0,m:])))
        print('two pulses N',N,'q',q,'s_R %.5f b %.5f'%(s,b),'\n   '+'\n   '.join(o),flush=True)
