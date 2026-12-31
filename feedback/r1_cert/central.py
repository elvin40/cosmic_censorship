"""Central test of R1.md 3.4 (Theorem 1): linear response d(t,0) at the zeros t0+jH of phi_c' for smooth perturbations, and checks of the return-map identity.
Frame: t=-log r_C(background ray V), x=r/r_C at fixed label V; at a zero of phi_c' the value d(t0,0) equals the response at fixed central time u.
Background: s1 (dss polynomials on [0,1]); s2,s3 (ladder/, elements on [0,1.08]); s51 (index/sol, drift). usage: central.py NAME steps"""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','4'); sys.dont_write_bytecode=True
import numpy as np, json, resource, time
from scipy.linalg import expm; from scipy.interpolate import make_interp_spline; from scipy.optimize import brentq
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../third',D+'/../ladder']
def background(nm):
    """x, H (basic time), sg (h(t+H)=sg*h+c0), c0, hfun(t) -> (nt,nx), jac(h) -> (rhs,L), row evaluating at x=1, D"""
    if nm=='s1':
        import dss; from bg import load; p,u=load('s1',48,64); H=.5/u[p.n]; h=u[:p.n].reshape(p.nt,p.nx); t=np.arange(p.nt)/p.nt*H; q=np.r_[t-H,t,t+H,H*2]; sp=make_interp_spline(q,np.vstack([-h,h,-h,h[:1]]),k=9,axis=0)
        e1=np.zeros(p.nx); e1[-1]=1; return p.o.x,H,-1.,0.,sp,lambda h:dss.rhs(p.o,h,True),e1,(lambda h:dss.geo(p.o,h)),p.o.ev
    import full
    if nm in('s2','s3'):
        s,h,H=full.load(D+'/../ladder/'+{'s2':'s2r','s3':'s3a'}[nm]+'.npz'); t=s.t(H); sp=make_interp_spline(np.r_[t-H,t,t+H,2*H],np.vstack([-h,h,-h,h[:1]]),k=9,axis=0); sg,c0=-1.,0.
    else:
        z=np.load(D+'/../index/sol/last_%s.npz'%nm); s=full.S(len(z['h']),int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04); assert abs(s.x-z['x']).max()<1e-12
        H=float(z['P']); c0=float(z['kap'])*H; t=s.t(H); h=z['h']+float(z['kap'])*t[:,None]; sp=make_interp_spline(np.r_[t-H,t,t+H,2*H],np.vstack([h-c0,h,h+c0,h[:1]+2*c0]),k=9,axis=0); sg=1.
    return s.x,H,sg,c0,sp,lambda h:s.rhs(h,True),s.eC,None,s.ev
if __name__=='__main__':
    nm,m=sys.argv[1],int(sys.argv[2]); T0=time.time(); x,H,sg,c0,hf,jac,eC,_,ev=background(nm); nx=len(x); dh=hf.derivative()
    q=np.linspace(0,H,200,endpoint=False); print(nm,'basic time H=%.6f sign %+d drift %.4f nx %d; residual of the background equation %.1e'%(H,sg,c0,nx,max(abs(dh(a)[None]-jac(hf(a)[None])[0]).max() for a in q[::20])),flush=True)
    p=lambda t:float(dh(t)[0]); pv=np.array([p(a) for a in np.r_[q,H]]); zs=[brentq(p,a,b) for a,b,f,g in zip(np.r_[q,H][:-1],np.r_[q,H][1:],pv[:-1],pv[1:]) if f*g<0]; print('zeros of phi_c\' in one basic time:',np.round(zs,5),'max|phi_c\'| %.3f'%abs(pv).max())
    t0=zs[0]; dt=H/m; r3=np.sqrt(3)/6; M=np.eye(nx); half=[]
    for i in range(m):
        tt=t0+(i+np.array([.5-r3,.5+r3]))*dt; L=jac(hf(tt))[1]; M=expm(dt/2*(L[0]+L[1])+np.sqrt(3)/12*dt*dt*(L[1]@L[0]-L[0]@L[1]))@M
    np.savez(D+'/M_%s.npz'%nm,M=M,t0=t0,H=H,x=x)
    S=sg*M; w,V=np.linalg.eig(S); o=np.argsort(-abs(w)); w,V=w[o],V[:,o]; print('leading rates (argument/pi):',' '.join('%.4f(%.2f)'%(np.log(abs(z))/H,np.angle(z)/np.pi) for z in w[:12]))
    print('central value of the leading eigenvector / its maximum on [0,1]: %.4f'%(abs(V[0,0])/abs(V[x<=1,0]).max()))
    h0=hf(t0); mean0=h0.mean()
    for name,psi in (('amplitude: psi=h(t0)-h(t0,0)',h0-h0[0]),('psi=x^2',x**2),('psi=exp(-20(x-.5)^2)',np.exp(-20*(x-.5)**2)),('control psi=d_t h (phase)',dh(t0))):
        d=psi/abs(psi).max(); r=[d[0]]
        for j in range(8): d=S@d; r.append(d[0])
        r=np.array(r); g=np.log(abs(np.diff(r)[1:]/np.diff(r)[:-1]))/H; print('%-30s'%name,'chi_j:',' '.join('%.3e'%a for a in r),'| rate of increments:',' '.join('%.4f'%a for a in g),flush=True)
    k=int((np.log(abs(w))/H>1e-3).sum()); W=np.linalg.inv(V); d=np.exp(-20*(x-.5)**2)+0j
    c=W@d; c[:k]=0; r=[(V[0]*w**j)@c for j in range(9)]; print('negative control, components on the %d growing multipliers of the matrix removed: chi_j:'%k,' '.join('%.3e'%a.real for a in r))
    print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20,'%.0fs'%(time.time()-T0))
