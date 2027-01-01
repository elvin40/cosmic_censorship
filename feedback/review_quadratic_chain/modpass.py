"""(P1) and (J2) on changed backgrounds, with and without the quotient. Environment as in j3.py. Field-equation defect printed (relative, in L2 of h_t at 24 times)."""
from j3 import *
nm,N=sys.argv[1],int(sys.argv[2]); b=load(nm,N); tx,gx=.75,.4; de=[]
for s in np.arange(24)/24:
    f=b.bg(s); x=f['x']; e=1e-4; ht=(b.hat(s+e,x)-b.hat(s-e,x))/(2*e*b.H); rh=(f['B']-x)*f['hx']+f['a']*f['W']*f['th']; q=f['xs']; de.append((((ht-rh)**2*q).sum()/(ht**2*q).sum())**.5)
T=TAG+'_'+nm; fx=b.bg((b.tf+tx)/b.H); o=[]
for lab,te,a,c in (('P1',-1.,2,1),('J2',-2.,10,None)):
    P=prop(b,te,tx,T,N); L=prop(b,tx-b.H,te,T,N); fe=b.bg((b.tf+te)/b.H)
    for quot in (True,False):
        Fx=Fr(b,fx,W(fx,2),quot); Fe=Fr(b,fe,W(fe,a,c=c),quot); ux=Fx.ax(fx['hx']); ue=Fe.ax(fe['hx'] if lab=='P1' else plateau(fe['x'],fe['rc'],2.08*b.H)*fe['th']); M,R=red(P,Fe,Fx),red(L,Fx,Fe); th=thresh(M,ue,ux,gx,Fe); dl=maxexit(R,ux,ue,gx,Fx); o.append('%s%s %.3f<%.3f%s'%(lab,'' if quot else ' without quotient',th,dl,', margin at 0.15: %.3f'%low(M,ue,ux,.15,gx,Fe.e,Fe.i)[0] if lab=='P1' else ''))
print(nm,TAG,'relative defect of the field equation: median %.2f max %.2f | '%(np.median(de),max(de))+' | '.join(o),flush=True)
