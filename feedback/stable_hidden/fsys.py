"""Self-similar hedgehog solutions (target dF^2+lam sin^2F dOmega^2, coupling al) with F as independent variable.
P=A dF/dlog rho, d=(A-B)/al, B=1-2 al lam sin^2F:  d_F=2(lam sin2F-P), P_F=lam P sin2F/d-B-2 al d.
Interior: F in (0,pi/2), d>0, d=0 at both ends. Exterior: g=F-pi/2, e=-d>0. A=0: marginal sphere. e->0 with P<0: future cone.
Runs: controls against stable_naked/hom.py, switch by bisection, critical exterior, bounds 1<=P0<=1+al."""
import sys; sys.path.insert(0,'../stable_naked')
import numpy as np; from scipy.integrate import solve_ivp; from scipy.optimize import brentq
def ext(P0,al,lam=1.,tol=1e-12,gmax=60.,dense=False):
    f=lambda g,y:[2*(y[1]+lam*np.sin(2*g)),lam*y[1]*np.sin(2*g)/y[0]-1+2*al*lam*np.cos(g)**2+2*al*y[0]]
    # start: P_g(0)=lam-1+2 al lam (e~2 P0 g)
    g0=1e-6; P1=lam-1+2*al*lam; A=lambda g,y:1-2*al*lam*np.cos(g)**2-al*y[0]
    tr=lambda g,y:(A(g,y)-(.5-al*lam)) if y[1]>0 else 1.
    nk=lambda g,y:(A(g,y)-.5) if y[1]<0 else -1.
    tr.terminal=nk.terminal=True; nk.direction=1; tr.direction=-1
    q=solve_ivp(f,[g0,gmax],[2*P0*g0+(P1+2*lam)*g0**2,P0+P1*g0],rtol=tol,atol=tol*1e-2,method='DOP853',events=[tr,nk],dense_output=dense)
    return (1 if len(q.t_events[0]) else -1 if len(q.t_events[1]) else 0),q
def P0star(al,lam=1.,tol=1e-12,lo=.2,hi=3.):
    """separatrix value: trapped for P0>P0star, naked below (checked by scan in main)"""
    for _ in range(45):
        m=(lo+hi)/2; s=ext(m,al,lam,tol)[0]
        if s==0: break
        lo,hi=(lo,m) if s>0 else (m,hi)
    return (lo+hi)/2
def P0int(al,tol=1e-12):
    """interior n=0, lam=1, second method: shoot from C (h=pi/2-F) to the regular center d=P=0 at h=pi/2"""
    def side(P0):
        f=lambda h,y:[2*(y[1]-np.sin(2*h)),-y[1]*np.sin(2*h)/y[0]+1-2*al*np.cos(h)**2+2*al*y[0]]
        h0=1e-6; a=lambda h,y:y[0]; a.terminal=True; b=lambda h,y:y[1]; b.terminal=True
        q=solve_ivp(f,[h0,np.pi/2-1e-6],[2*P0*h0-(2*al+2)*h0*h0,P0-2*al*h0],rtol=tol,atol=1e-16,method='DOP853',events=[a,b])
        return -1 if q.status==1 or q.t[-1]<np.pi/2-1e-3 else 1   # too small P0: d and P reach 0 before the center
    lo,hi=.95,1+al+.05; sl=side(lo); assert side(hi)!=sl
    for _ in range(50):
        m=(lo+hi)/2; k=side(m)
        if k==0: break
        lo,hi=(m,hi) if k==sl else (lo,m)
    return (lo+hi)/2
if __name__=='__main__':
    import hom
    G=[hom.Grid(8,10),hom.Grid(10,14)]
    for al in (.03,.0688,.1,.3):
        for g in G:
            v=hom.flat_start(g)
            v=hom.newton(g,v,0.,1.)
            for a in np.linspace(0,al,max(2,int(al/.03)+1))[1:]: v=hom.newton(g,v,a,1.)
            b=v[2*g.N-1]; P0=b*(1-2*al); print(al,'b',b,'P0',P0,'second method',P0int(al) if 1 else 0,'in [1,1+al]:',1<=P0<=1+al,'P0*',P0star(al),P0star(al,tol=1e-9),'F-system:',ext(P0,al)[0],'hom:',hom.exterior(b,al,1.)[0],flush=True)
