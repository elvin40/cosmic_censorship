"""Independent test of (P1) and (J2) on all grid functions; limit of narrow data by rays. usage: passage.py NAME N"""
from lib import *
def rays(b,t0,t1,y,n=1200):
    """ingoing rays dx/dt=-(B-x), I=int(3aB/x-1)dt: squared amplification of a peak of p of width ->0 in int p^2 dx"""
    x=np.array(y,float); I=0*x; h=(t1-t0)/n
    for k in range(n):
        f=b.bg((b.tf+t0+(k+.5)*h)/b.H); g=lambda c,z:np.interp(z,f['x'],c); v=lambda z:-(g(f['B'],z)-z); m=np.clip(x+h/2*v(x),0,1); I+=h*(3*g(f['a']*f['W'],m)-1); x=np.clip(x+h*v(m),0,1)
    return x,I
def wat(f,w,x): return np.exp(np.interp(np.log(np.maximum(x,1e-9)),np.log(f['x'][1:-1]),np.log(w[1:-1])))
if __name__=='__main__':
    nm,N=sys.argv[1],int(sys.argv[2]); b=get(nm,N); tx=.75; fx=b.bg((b.tf+tx)/b.H); Fx=Fr(b,fx,W(fx,2)); ux=Fx.ax(fx['hx']); gx=.4
    for lab,te,a,c,axis,ge in (('P1',-1.,2,1,'h',.15),('J2',-2.,10,None,'R',None)):
        P=prop(b,te,tx,nm,N); L=prop(b,tx-b.H,te,nm,N); fe=b.bg((b.tf+te)/b.H); we=W(fe,a,c=c); Fe=Fr(b,fe,we); q=fe['hx'] if axis=='h' else plateau(fe['x'],fe['rc'],2.08*b.H)*fe['th']; ue=Fe.ax(q); M=red(P,Fe,Fx); R=red(L,Fx,Fe)
        s=np.linalg.svd(M,compute_uv=False); be=un(M.T@ux); v=un(R@ux); r1=1-(ue@be)**2; th=thresh(M,ue,ux,gx,Fe); dl=maxexit(R,ux,ue,gx,Fx); ce=(ue@v)**2; C2=(be@v)**2; n1=un(M@un(M.T@un(M@be))); g=ge or th*1.0001+.02
        mg,lm=low(M,ue,ux,g,gx,Fe.e,Fe.i); mu=np.exp(lm)
        X1=1/fe['rc']; y=fe['rc']*np.exp(np.linspace(np.log(.02),np.log(.999*X1),60)); z,I=rays(b,te,tx,y); wx=W(fx,2); f2=np.where(z>1e-6,np.exp(I)*wat(fx,wx,z)/wat(fe,we,y),0); k=int(f2.argmax())
        X=fe['x']/fe['rc']; core=(X<.3)&Fe.i; G=M.T@M; A=(np.outer(M.T@ux,M.T@ux)-gx*G)/mu-np.outer(ue,ue)+g*np.eye(b.N); mc=np.linalg.eigvalsh(A[np.ix_(core,core)])[0]/g; far=(X>5)&Fe.i; mf=np.linalg.eigvalsh(A[np.ix_(far,far)])[0]/g if far.any() else np.nan
        print('%s N %d H %.3f tf %.4f 1/rc(te) %.1f | %s te %.1f: threshold %.4f (rank-one bound %.4f) | delivered %.4f (cos2 of arriving image %.4f) cos2(v,b) %.3f | margin at ge %.3f: %.3f, bound 1-r1/ge %.3f | singular values of P, ratio %.1e %.1e | cos2(u_x, leading image) %.3f'%(nm,N,b.H,b.tf,X1,lab,te,th,r1,dl,ce,C2,g,mg,1-r1/g,s[1]/s[0],s[2]/s[0],(n1@ux)**2),flush=True)
        print('     narrow limit: largest gx f^2/(mu ge) %.3f at X_e %.2f (arrives at X %.2f), needed < 1 | smallest eigenvalue on data in X<0.3: %.3f, in X>5: %.3f'%(gx*f2[k]/(mu*g),y[k]/fe['rc'],z[k]/fx['rc'],mc,mf),'| f^2/s1^2 at X_e='+' '.join('%.1f:%.1e'%(y[j]/fe['rc'],f2[j]/s[0]**2) for j in range(20,60,5)),flush=True)
