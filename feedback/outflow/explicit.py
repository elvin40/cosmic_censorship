"""Explicit perturbations P(t0) given by formulas in the background at t0; q along C for 4H; 24 start phases.
Report: share of phases with M>0 for all t in [t0,t0+4H]; mean loss L over windows [0,H],[H,2H],[3H,4H] against 2 kappa (mean over t of 1+a minus growth of log q); worst phase.
dtheta=w theta (w>=0) gives dm>=0 at every radius on the initial cone.  usage: explicit.py names"""
import sys; from kern import *
def cands(b,i):
    o=b.o; x=b.x; xi=o.xi; th=b.th[i]; h=b.hs[i]; fromtau=lambda t:t+o.I@(t*xi); rc=b.rc[i]
    w=lambda s:np.exp(-(x/s)**2)
    return {'h (amplitude)':h-h[0],'dth=th^3':fromtau(th**3),'dth=th exp(-(x/.5)^2)':fromtau(th*w(.5)),'dth=th exp(-(x/.1)^2)':fromtau(th*w(.1)),'dth=th exp(-(x/2rc)^2)':fromtau(th*w(2*rc)),'dth=th(1-exp(-(x/.5)^2))':fromtau(th*(1-w(.5))),'dth=th kap^2':fromtau(th*b.ka[i]**2),'dth=x theta':fromtau(x*th),'dth=theta a(x)':fromtau(th*b.a[i])}
if __name__=='__main__':
    for nm in sys.argv[1:]:
        b,E,h,Q,sg,a=build(nm); H=b.H; kap=np.trapezoid(a)/NS; dt=H/NS; pos={}; L={}; fst={}; fall={}
        for p0 in range(0,NS,5):
            C=cands(b,p0*b.st); K=list(C); Y=np.array([C[k] for k in K]).T; Y=Y/abs(Y).max(0); q=[Q[p0]@Y]; s=np.zeros(len(K)); S=[s.copy()]; A=[a[p0]]
            for n in range(4*NS):
                j=(p0+n)%NS; Y=E[j]@Y; z=abs(Y).max(0); Y/=z; s+=np.log(z); q.append(Q[j+1]@Y); S.append(s.copy()); A.append(a[j+1]); Y=Y*(sg if j==NS-1 else 1)
            q=np.array(q)*1.; S=np.array(S); ia=np.r_[0,np.cumsum((np.array(A)[1:]+np.array(A)[:-1])/2*dt)]; lq=np.log(abs(q)+1e-300)+S; t=np.arange(4*NS+1)*dt
            for k,nn in enumerate(K):
                g=q[:,k]*np.sign(q[0,k]); pos.setdefault(nn,[]).append((g>0).all()); bad=np.where(g<=0)[0]; fst.setdefault(nn,[]).append(bad[0]/NS if len(bad) else np.inf); l=[1+(ia[u]-ia[v])/H-(lq[u,k]-lq[v,k])/H for v,u in ((0,NS),(NS,2*NS),(3*NS,4*NS))]; L.setdefault(nn,[]).append(l)
                F=lq[:,k]-t*(1-kap)-(ia-kap*t); fall.setdefault(nn,[]).append((np.maximum.accumulate(F)-F).max())
        print('%s kappa %.4f border 2kappa %.4f, leading mode: see flux.log'%(os.path.basename(nm),kap,2*kap))
        for nn in K:
            l=np.array(L[nn]); f=np.array(fst[nn]); print('   %-26s M>0 at all t: %2d/%2d phases | earliest sign change %.2f H | mean L, worst phase (median): first H %+.2f (%+.2f), second H %+.2f (%+.2f), fourth H %+.2f (%+.2f) | windows below border: %.2f %.2f %.2f'%(nn,sum(pos[nn]),len(pos[nn]),f.min(),l[:,0].max(),np.median(l[:,0]),l[:,1].max(),np.median(l[:,1]),l[:,2].max(),np.median(l[:,2]),*(l<2*kap).mean(0)),flush=True)
