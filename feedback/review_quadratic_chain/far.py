"""Lower bound of the passage threshold from narrow data near C. If M{Q_e>=0} in {Q_x>=0} with entry constant g: S-lemma gives mu with M^T Q_x M >= mu Q_e. Narrow p (<u,p> -> 0): gx f^2 <= mu g. Right singular vector p1 of M... mu(<ue,p>^2-g) <= |Mp|^2 (1-gx) for all unit p; p=ue: mu(1-g) <= (1-gx)|M ue|^2. So g/(1-g) >= gx f^2/((1-gx)|M ue|^2) =: r, threshold >= r/(1+r).
usage: far.py tau_e a names:N"""
from passage import *
te,a=float(sys.argv[1]),float(sys.argv[2])
for q in sys.argv[3:]:
    nm,N=q.split(':'); N=int(N); b=get(nm,N); tx=.75; gx=.4; fx=b.bg((b.tf+tx)/b.H); fe=b.bg((b.tf+te)/b.H); P=prop(b,te,tx,nm,N); wx,we=W(fx,2),W(fe,a); Fx,Fe=Fr(b,fx,wx),Fr(b,fe,we); ux=Fx.ax(fx['hx']); ue=Fe.ax(plateau(fe['x'],fe['rc'],2.08*b.H)*fe['th']); M=red(P,Fe,Fx)
    y=1-np.exp(np.linspace(np.log(.9),np.log(1e-4),60)); y=y[y>5*fe['rc']]; z,I=rays(b,te,tx,y); lz=lambda f,w,x:np.where(x>.9,np.interp(x,f['x'][1:-1],w[1:-1]/(1-f['x'][1:-1]))*(1-x),wat(f,w,x)); f2=np.exp(I)*lz(fx,wx,z)/lz(fe,we,y); k=int(f2.argmax()); nu=np.linalg.norm(M@ue)**2; r=gx/(1-gx)*f2[k]/nu; th=thresh(M,ue,ux,gx,Fe); X=fe['x']/fe['rc']
    # the same on the grid: data with x>1/2 only
    G=M.T@M; j=(fe['x']>.5)&Fe.i; s=np.linalg.eigvalsh(G[np.ix_(j,j)])[-1]
    print('%s tau_e %.1f a %g 1/rc %.1f: threshold %.3f | narrow data: f^2/|P ue|^2 %.2e at x_e %.4f (x at exit %.4f), lower bound of the threshold %.4f | data in x>1/2 on the grid: |P|^2/|P ue|^2 %.2e'%(nm,te,a,1/fe['rc'],th,f2[k]/nu,y[k],z[k],r/(1+r),s/nu),flush=True)
