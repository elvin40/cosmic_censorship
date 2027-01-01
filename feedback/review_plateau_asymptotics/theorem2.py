"""Hypotheses (i), (ii) of Theorem 2 at computed periods. Model step S0: frozen core with the momentary g (own operator, matrix exponential), area-radius frame, over one step H/48; data: 50 splines in asinh X, orthogonal to V_x.
gamma_model: constant delivered by S0 from 0.40; mu=sqrt(gamma_model)-sqrt(gamma_next), largest mu (gamma_next=0.40); eta: largest |(S-c S0)p|/|c S0 p| on the cone 0.40, c chosen best. Needed: (1+sqrt .4) eta <= mu.
Also the clock law (4.1) against the measured lambda. usage: theorem2.py NAMES"""
from chainlib import *; from scipy.linalg import expm; from scipy.interpolate import BSpline,make_interp_spline
def basis(X,Xm,m=50): u=np.arcsinh(X/2)/np.arcsinh(Xm/2); t=np.r_[[0]*3,np.linspace(0,1,m-2),[1]*3]; return np.nan_to_num(BSpline(t,np.eye(m),3)(np.minimum(u,1-1e-12)))
for nm in sys.argv[1:]:
    s=prepare(Sol(nm).prep()); S=segs(s.b,nm,NG[nm]); n=len(s.ks)-1; q=3**.5; e=[]
    for t,l,z in zip(s.t,s.lam,s.zr):
        f=s.b.bg((s.b.tf+t)/s.H); sg=-np.sign(f['th'][f['x']/f['rc']<2][-1])*-1; c=np.clip(sg*f['th'][-1],-1,1); z=np.clip(-(1+q*c)/(q+c),-1,1); e.append(abs((1+1/q)/(1-z/q)/l-1))
    print(nm,'clock law (4.1): largest relative error %.3f'%max(e[2:]))
    for i in (1,n//3,2*n//3,n-1):
        k=s.ks[i]; f,f1=s.f[k],s.f[k+1]; F,F1=s.fr[k],s.fr[k+1]; X,X1=f['x']/f['rc'],f1['x']/f1['rc']; B=basis(X,X[-1]); Z=F.pr(F.r[:,None]*B); U,sv,Vt=np.linalg.svd(Z,full_matrices=False); j=sv>1e-5*sv[0]; T=Vt[j].T/sv[j]; V=(F.e@(F.r[:,None]*(B@T)))/(F.e@(F.r*f['Vx'])); P=B@T-np.outer(f['Vx'],V)       # representative orthogonal to V_x
        s0,s1=[np.interp(s.tn[a],s.t,s.S) for a in (k,k+1)]; g=np.interp((s0+s1)/2,s.S,s.g); E=expm(FZ.op(g,0.)*(s1-s0)); Vz=np.interp(FZ.X,X,f['Vx']); P0=basis(FZ.X,X[-1])@T-np.outer(Vz,V); Y=make_interp_spline(FZ.u,E@P0,k=3)(np.minimum(np.arcsinh(2*X1),FZ.u[-1]))
        M=F1.pr(F1.r[:,None]*(S[k]@P)); M0=F1.pr(F1.r[:,None]*Y); u=U[:,j].T@s.aL[k]; best=(9,0); c0=np.sqrt((M**2).sum()/(M0**2).sum())
        def eta(c):
            D=(M-c*M0); A=D.T@D; C=c*c*(M0.T@M0); lo,hi=0.,3.
            while hi-lo>1e-3:
                t=(lo+hi)/2; W_=t*t*C-A; ok=any(np.linalg.eigvalsh(W_-m*np.trace(W_)/len(u)*0-m*(np.outer(u,u)-.4*np.eye(len(u))))[0]>=0 for m in np.geomspace(1e-5,10,90)*np.linalg.norm(C,2)); lo,hi=(lo,t) if ok else (t,hi)
            return hi
        h=min(eta(c0*x) for x in (.9,.95,.98,1.,1.02,1.05)); gm=maxexit(M0,u,s.aL[k+1],.4); gt=maxexit(M,u,s.aL[k+1],.4); mu=np.sqrt(gm)-np.sqrt(.4); print('   tau %.2f step ds %.3f: 0.40 -> model %.3f, true flow %.3f | largest mu %.4f, eta %.3f, needed eta <= %.4f'%(s.tn[k],s1-s0,gm,gt,mu,h,mu/(1+.4**.5)),flush=True)
