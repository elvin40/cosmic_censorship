"""Test of hypothesis (D): |DK_c(y;h)[g]| <= C*DK_c(y;h)[h] for y near the first singular label, on both sides of threshold.
Derivatives are first Taylor coefficients carried by refcode/ref.py. args: line N. Checkpoint: one json per line and N."""
import sys,json,os;sys.path.insert(0,'../refcode')
from crit import *
F={'pulse':(4.5,lambda v:v*np.exp(-((v-1.2)/.35)**2)),'pair':(5.2,lambda v:np.exp(-((v-1)/.3)**2)-.55*np.exp(-((v-2.2)/.5)**2)),'wave':(4.5,lambda v:np.sin(3*v)*np.exp(-((v-1.)/.8)**2))}
nm,N=sys.argv[1],int(sys.argv[2]);out='domin_%s_%d.json'%(nm,N)
if os.path.exists(out): sys.exit('done already')
R,f=F[nm];c,G=cray(R,f);v,vp=G(1e-8)(N);h=f(v);t=thr(v,vp,h);y=v[::2]
B={'b0.5':np.exp(-((v-.5)/.2)**2),'b1':np.exp(-((v-1.)/.2)**2),'b1.5':np.exp(-((v-1.5)/.3)**2),'lin':v*np.exp(-v),'cos4':np.cos(4*v),'shift':np.gradient(h,np.arange(N))/vp,'dilation':v*np.gradient(h,np.arange(N))/vp}
E=go(v,vp,t*(1-1e-12)*h)[1];K=Klog(E,vp[::2])[0];V=y[int(np.argmax(K[:-2]))]
B['nV']=np.exp(-((v-V+.1)/.05)**2);B['cos20']=np.cos(20*v)
res=dict(line=nm,N=N,threshold=t,V=float(V),rows=[])
print(nm,N,'threshold %.10f V %.6f end %.2f'%(t,V,R),flush=True)
for sg in (-1,1):
    for e in 10.**-np.arange(1,10.1,1 if N<1000 else 3):
        s=t*(1+sg*e);D={}
        for g in ['h']+list(B):
            A,E,C,T,last,n=go(v,vp,np.array([s*h,s*h if g=='h' else B[g]]));k=Klog(E,vp[::2]);m=max(0,last//2-(3 if sg>0 else 0));D[g]=k[1][:m]/(1 if g!='h' else 1);k0=k[0][:m];cm=C[:m,8]
        yy=y[:len(k0)];ok=(yy>.6*V)&(cm<.02)&np.isfinite(k0)
        if ok.sum()<5: continue
        ka=D['h'][ok];lo=ka/(2*np.expm1(k0[ok]));row=dict(e=sg*e,ymax=float(yy[ok][-1]),Kmax=float(k0[ok].max()),kmin=float(ka.min()),kmax=float(ka.max()),Emin=float(lo.min()),g={})
        for g in B:
            q=D[g][ok]/ka;row['g'][g]=[float(q.min()),float(q.max()),float(q[np.argmax(ka)])]
        res['rows'].append(row);print('%+.0e y<=%.4f K %.2f kappa %.2e..%.2e kappa/2(e^K-1)>=%.2f | '%(sg*e,row['ymax'],row['Kmax'],row['kmin'],row['kmax'],row['Emin'])+' '.join('%s [%.2f,%.2f;%.3f]'%(g,*row['g'][g]) for g in B),flush=True)
# direct check of the limit ratio: derivative of the threshold amplitude in direction g is -ratio*t/... : thr(h+d g)
for g in B:
    d=1e-4;tp,tm=[thr(v,vp,h+z*d*B[g]) for z in (1,-1)];res.setdefault('dthr',{})[g]=float(-(tp-tm)/(2*d)/t**2*t/1);print(g,'-dlog t/dg / t = %.4f'%(-(tp-tm)/(2*d)/t/t))
json.dump(res,open(out,'w'),indent=1)
