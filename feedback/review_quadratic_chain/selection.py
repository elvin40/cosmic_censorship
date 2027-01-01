"""Selection on solutions 2, 3, 4 only, evaluation on 5, 6, 7 and the drift solutions. (P1): entry weight X^2(1+X^2)^(-(a+2)/2)(1-x)*(1/(1+X^2)+1/X0^2), axis h_x, tau_e=-1. (J2): X^2(1+X^2)^(-(a+2)/2)(1-x), axis plateau x theta, tau_e in -1.5,-2,-2.5.
Rule: largest min over 2,3,4 of delivered / max over 2,3,4 of threshold; gamma_e = geometric mean of these two numbers."""
from passage import *
SEL=[('2',260),('3',260),('4',300)]; TEST=[('5C',360),('6A',400),('6B',400),('7',440),('7b',440),('21',260),('31',260),('41',260),('51',260),('61',260),('32',320)]; tx,gx=.75,.4
def val(nm,N,te,wf,axis):
    b=get(nm,N); fx=b.bg((b.tf+tx)/b.H); fe=b.bg((b.tf+te)/b.H); Fx=Fr(b,fx,W(fx,2)); Fe=Fr(b,fe,wf(fe)); ux=Fx.ax(fx['hx']); ue=Fe.ax(fe['hx'] if axis=='h' else plateau(fe['x'],fe['rc'],2.08*b.H)*fe['th']); M=red(prop(b,te,tx,nm,N),Fe,Fx); R=red(prop(b,tx-b.H,te,nm,N),Fx,Fe); return thresh(M,ue,ux,gx,Fe),maxexit(R,ux,ue,gx,Fx),M,ue,ux,Fe
P1=[((a,X0),-1.,(lambda f,a=a,X0=X0:W(f,a)*(1/(1+(f['x']/f['rc'])**2)+1/X0**2)),'h') for a in (1,2,3,4) for X0 in (3,10,30)]
J2=[((A,te),te,(lambda f,A=A:W(f,A)),'R') for A in (4,6,8,10,12) for te in (-1.5,-2.,-2.5)]
for lab,C in (('P1',P1),('J2',J2)):
    best=None
    for key,te,wf,ax in C:
        q=[val(nm,N,te,wf,ax)[:2] for nm,N in SEL]; t,d=max(x[0] for x in q),min(x[1] for x in q); print(lab,key,'solutions 2-4: thresholds',' '.join('%.3f'%x[0] for x in q),'delivered',' '.join('%.3f'%x[1] for x in q),flush=True)
        if best is None or d/t>best[0]: best=(d/t,key,te,wf,ax,(d*t)**.5)
    _,key,te,wf,ax,g=best; print(lab,'SELECTED',key,'gamma_e %.3f'%g)
    for nm,N in SEL+TEST:
        t,d,M,ue,ux,Fe=val(nm,N,te,wf,ax); print('   %s: threshold %.3f < gamma_e %.3f < delivered %.3f : %s | margin %.3f'%(nm,t,g,d,'holds' if t<g<d else 'FAILS',low(M,ue,ux,g,gx,Fe.e,Fe.i)[0]),flush=True)
