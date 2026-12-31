"""Just above a singular amplitude s0: (1) first trapped sphere, (2) last cone with a regular center (v_* on the grid), (3) label Y(eps) from which (E) alone forces a trapped sphere:
min over rays of lambda(y,.;s0) <= 1-(1+eps)^-2. Just below s0: min of 1-mu for rays v<=V, constant in the outflow law, slope S=(V-y) dK_c/dy. Evolution: refcode/ref.py (read only)."""
import sys;sys.path.insert(0,'<repo>/feedback/refcode')
from ref import *;from crit import thr,cray
G=lambda v,c,w:np.exp(-((v-c)/w)**2)
I=lambda v:G(v,1.,.3);O_=lambda v:G(v,5.,.4)
v,vp=lin(2.9,1601);TI=thr(v,vp,I(v));v,vp=lin(6.5,3201);TO=thr(v,vp,O_(v),1e-13);two=lambda v:TI*I(v)+1.08*TO*O_(v)
L={'one pulse':(4.5,lambda v:v*G(v,1.2,.35),None),'pair':(5.2,lambda v:G(v,1.,.3)-.55*G(v,2.2,.5),None),'two opposite':(5.,lambda v:G(v,1.,.3)-.7*G(v,2.,.25),None),
 'two pulses, shell':(6.5,two,None),'two pulses, core':(6.5,two,2.9)}
for n,(R,f,cut) in L.items():
    V=cray(cut or R,f,601,.23,1e-8)[0]
    for N in (801,1601):
        v,vp=clus(R,N,V,1e-3*V,.75);m=N
        if cut: m=int(np.searchsorted(v,cut));m+=1-m%2
        s0=thr(v[:m],vp[:m],f(v)[:m],1e-15)
        A,E,C,T,last,na=go(v[:m],vp[:m],s0*(1-1e-13)*f(v)[:m],store=2);y=v[:m:2];lam=(A[:,0,0]+vp[:m])/vp[:m]
        Kc=Klog(E,vp[:m:2])[0];ok=np.arange(last//2);jV=2*int(np.nanargmax(Kc[ok]));V1=v[jV]
        ml=np.array([lam[h,2*h:].min() for h in ok]);mu=0.;of=0.
        for h in ok[:jV//2-3]:
            j=np.arange(2*h+4,jV+1);mu=max(mu,(2*A[h,3,0,j]/A[h,1,0,j]).max())
            r=A[:jV//2-3,1,0,jV];ms=A[:jV//2-3,3,0,jV]
            d=1-r[h+1:]/r[h];q=(d>1e-3)&(d<.5)
            if q.any(): of=max(of,((ms[h]-ms[h+1:])[q]/r[h]/(2*d+d*np.log(1/d))[q]).max())
        w=(V1-y[ok]>3e-3*V1)&(V1-y[ok]<.5*V1);S=((V1-y[ok])*np.gradient(Kc[ok],y[ok]))[w]
        print('%s N=%d s0 %.10f V %.5f | below s0: min(1-mu), v<=V: %.3f; outflow/(2d+d log 1/d) max %.3f; S in [%.2f,%.2f]; lambda_c(V) %.2e'%(n,N,s0,V1,1-mu,of,S.min(),S.max(),np.exp(-Kc[ok].max())),flush=True)
        for e in 10.**-np.arange(2,9.1,1):
            g=s0*(1+e)*f(v);k=one(v,vp,g);la=go(v,vp,g)[4]
            q=np.where(ml<=1-(1+e)**-2)[0];Y=V1-y[q[0]] if len(q) else np.nan
            t='trapped at V-y %.4f, (v-V)/(V-y) %+.2f, r %.2e'%(V1-k[3][0],(k[3][1]-V1)/(V1-k[3][0]),k[3][2]) if k[0]==TRAP else ('REG' if k[0]==REG else 'unresolved')
            print('   eps %.0e: %s | V-v_* (grid) %.4f | V-Y from (E) %.2e'%(e,t,V1-v[la],Y),flush=True)
