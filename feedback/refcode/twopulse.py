"""Two naked amplitudes on one line (ANALYTIC.md 7.1). Shell threshold s_R and inner threshold b; class and first trapped cone on both sides of each. Domain [0,6.5], grid clustered at the critical ray concerned."""
from lines import *
Ri=2.9;I=lambda v:EL.G(v+1e-300,1,.3);O_=lambda v:EL.G(v+1e-300,5,.4);v,vp=lin(Ri,1601);TI=thr(v,vp,I(v));v,vp=lin(6.5,3201);TO=thr(v,vp,O_(v),1e-13)
for q in (1.03,1.08,1.2):
    f=lambda v:TI*I(v)+q*TO*O_(v);ci=cray(Ri,f,801,.23,1e-6)[0];co=cray(6.5,f,1201,.23,1e-4)[0]
    for nm,c in (('shell threshold s_R',co),('inner threshold b',ci)):
        for N in (601,1201):
            gr=lambda m:clus(6.5,m,c,.02*c,.55);v,vp=gr(2*N-1)
            if nm[0]=='s': t=thr(v,vp,f(v),1e-12)
            else:
                m=int(np.searchsorted(v,Ri));m+=1-m%2;t=thr(v[:m],vp[:m],f(v)[:m],1e-14)
            print('q %.2f %s N %d,%d: %.7f, critical ray %.4f'%(q,nm,N,2*N-1,t,c));o=[]
            for e in (-1e-1,-1e-2,-1e-3,-1e-4,-1e-5,-1e-6,-1e-7,0.,1e-7,1e-6,1e-5,1e-4,1e-3,1e-2):
                k,a,b=classify(f,t*(1+e),gr,N);o.append('%+.0e:%s'%(e,'REG' if k==REG else 'TRAP(cone %.3f, r %.3g)'%(b[3][0],b[3][2]) if k==TRAP else 'UNR(%d,%d)'%(a[0],b[0])))
            print('    '+' '.join(o),flush=True)
