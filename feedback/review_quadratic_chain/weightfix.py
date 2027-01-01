"""Passage threshold (axis plateau solution x theta, tau_e=-2) for w = w10 + eps*w4, both normalized at X=1; delivered value; narrow data near C"""
from passage import *
for q in sys.argv[1:]:
    nm,N=q.split(':'); N=int(N); b=get(nm,N); te,tx,gx=-2.,.75,.4; fx=b.bg((b.tf+tx)/b.H); fe=b.bg((b.tf+te)/b.H); P=prop(b,te,tx,nm,N); L=prop(b,tx-b.H,te,nm,N); Fx=Fr(b,fx,W(fx,2)); ux=Fx.ax(fx['hx']); o=[]
    for eps in (0,1e-3,3e-3,1e-2,3e-2,.1):
        we=W(fe,10)*2**6+eps*W(fe,4)*2**3; Fe=Fr(b,fe,we); ue=Fe.ax(plateau(fe['x'],fe['rc'],2.08*b.H)*fe['th']); M=red(P,Fe,Fx); R=red(L,Fx,Fe); G=M.T@M; j=(fe['x']>.5)&Fe.i; o.append('%g: %.3f<%.3f (x>1/2: %.0e)'%(eps,thresh(M,ue,ux,gx,Fe),maxexit(R,ux,ue,gx,Fx),np.linalg.eigvalsh(G[np.ix_(j,j)])[-1]/np.linalg.norm(M@ue)**2))
    print(nm,'rho_c(tau_x)^-1 %.1f rho_c(tau_e)^-1 %.1f |'%(1/fx['rc'],1/fe['rc']),' | '.join(o),flush=True)
