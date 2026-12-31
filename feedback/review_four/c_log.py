"""The two unresolved cases of RATIO 5.4: ref_log1_M_0.3_0 and ref_log1_M_1.5_0 (domain [0,1], structure at distance 1e-4 from the last ray). s4 with grid clustered at the last ray."""
import sys,os;os.chdir('../review_scan');sys.path[:0]=['.'];import cma as RC;os.chdir('../review_four');from s4 import *
for nm in ('0.3','1.5'):
    x=np.load('../review_scan/best/log1_M_%s_0.npy'%nm)
    for eps in (1e-6,1e-4):
        for N,ce in ((401,1e-6),(801,1e-6),(1601,1e-6),(1601,1e-8)):
            v,vp=sinhgrid(1.,N,1.,ce,.85);h=x@RC.basis('log1',v);t=thr(v,vp,h,1e-14);KK,SS,Kc,q=run(v,vp,ser(t*(1-eps)*h,(1-eps)*t*h));i=np.arange(0,N,2)[:,None];j=np.arange(N)[None]
            g=(j>=i+3)&(j>N//20)&(KK[:,0]>1e-6);E=np.where(g,KK[:,1]/(2*np.expm1(KK[:,0])),9);k=np.unravel_index(E.argmin(),E.shape);w=np.nanargmax(Kc[0]);print(nm,'eps %.0e N %d core %.0e s* %.8f code %d Kmax %.3f at 1-v=%.1e | min kappa/(2(e^K-1)) %.5f at 1-y=%.2e 1-v=%.2e | at last ray %.4f'%(eps,N,ce,t,q,Kc[0,w],1-v[w],E[k],1-v[2*k[0]],1-v[k[1]],Kc[1,-1]/2/np.expm1(Kc[0,-1])),flush=True)
