"""STEER.md Part 1. Units G=c=1. sig = s^2 scales every beam energy. Run: ../pairing/.venv/bin/python steer.py"""
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import solve_ivp, quad
P=print
# ---------- 1. trapped-surface constants (Eardley-Giddings, solution b(a)) ----------
b=lambda a:4*(1-a*a)/a*np.log((1+a*a)/(1-a*a))
r=minimize_scalar(lambda a:-b(a),bounds=(.1,.95),method='bounded',options=dict(xatol=1e-12)); bEG=-r.fun
P('1. EG b_max = %.4f mu at a = %.4f ; Yoshino-Rychkov .841*4 = %.3f ; simulation limit 2.5*2 = 5.0'%(bEG,r.x,.841*4))
assert abs(bEG-3.219)<1e-3
# check EG solution: |z'|^2 maps f to B^2 on the unit circle, and find min distance source -> curve C at b=0 and b_max
for a in(1e-3,r.x):
    t=np.linspace(0,2*np.pi,2001);w=np.exp(1j*t);z=lambda w:2*(1-a*a)/a*np.log((1+a*w)/(1-a*w))
    f=(1-a*a)**2/abs(1-a*a*w*w)**2; dz=4*(1-a*a)/(1-a*a*w*w)
    assert np.allclose(f/abs(dz)**2,1/16)
    P('   b = %.3f mu: distance from each source to curve C >= %.3f mu'%(b(a),abs(z(w)-z(a)).min()))
# ---------- 2. deflection ----------
def kick(E,rho,w,tau):               # null ray against a uniform disc beam, radius w, duration tau, profile sin^2
    g=lambda u:2/tau*np.sin(np.pi*u/tau)**2*(0<u<tau)
    F=lambda x:-4*E/x if abs(x)>w else -4*E*x/w**2
    s=solve_ivp(lambda u,y:[y[1],F(y[0])*g(u)],(0,tau),[rho,0],max_step=tau/400,rtol=1e-10,atol=1e-13);return s.y[1,-1]
P('2. dx/du / (-4E/d), d=100: thin %.6f ; w=3,tau=1: %.6f ; w=50,tau=10: %.6f'%tuple(kick(1,100,*q)/(-.04) for q in((.3,.01),(3,1),(50,10))))
# created beam: rest mass 2E at the origin decays at t=0 into two null beams along +z,-z (linearized, Lorenz gauge, conserved source)
# h_kk for the ray k=(1,0,0,-1): r>t: 8E/r ; r<t: 16E/(t-z). Total transverse kick = 1/2 int d_x h_kk
for th in(.05,.5,1.5,2.5):
    E,rho=1.,1.;R=rho/np.sin(th);z0=rho/np.tan(th)      # ray crosses the sphere r=t=R at angle th from +z
    before=quad(lambda z:-4*E*rho/(rho*rho+z*z)**1.5,z0,np.inf)[0]
    jump=16*E/(R*(1-np.cos(th)))-8*E/R                   # h_kk(inside)-h_kk(outside); front force 1/2*jump*(-sin th)*delta(t-r), d(t-r)/dl=1+cos th
    front=-.5*jump*np.sin(th)/(1+np.cos(th));after=0.    # t-z = const + 2 l on the ray and no x-dependence
    P('   created beam, angle %.2f: total kick*(rho/8E) = %.12f'%(th,(before+front+after)*rho/8/E))
# ---------- 3. three narrow beams ----------
D=lambda sig,E1,d,L:L*np.tan(2*np.arctan(4*E1*sig/d))
def window(E1,E2,E3,d,L,bc):
    mu=np.sqrt(E2*E3);f=lambda q:abs(D(q,E1,d,L)-D(1,E1,d,L))-bc*mu*q
    s12=d/(bc*np.sqrt(E1*E2))                              # beams 1+2 trap for sig>=s12
    top=min(s12,.999*d/(4*E1)); g=np.linspace(1,top,40001)[1:]; h=np.array(f(g))
    hi=brentq(f,1,g[np.argmax(h>0)]) if (h>0).any() else np.inf
    return brentq(f,1e-9,1),hi,s12
P('3. windows (lo,hi) in s^2, s12 = start of trapping by beams 1+2')
for p in((1,1,1,100,1000),(1,1,1,100,100),(1,1,1,100,60),(1,1,1,100,30),(1,1,1,30,200),(1,1,1,1000,10000),(1,1,64,1000,2e5)):
    for bc in(bEG,3.364,5.,8.):P('   E=%s d=%g L=%g b_c=%.2f: lo %.4f hi %.4f s12 %.2f'%(p[:3],p[3],p[4],bc,*window(*p,bc)))
rng=np.random.default_rng(0);n=[0,0,0]
for _ in range(4000):                                   # scan
    E2,E3=10**rng.uniform(-1.5,1.5,2);d=10**rng.uniform(1,3.5)*max(1,np.sqrt(E2));L=d*10**rng.uniform(-1.5,2)
    if d<8*np.sqrt(E2)*1.5 or d<6:continue               # beams 1,2 must not trap at s=1
    lo,hi,s12=window(1,E2,E3,d,L,5.);rr=5*np.sqrt(E2*E3)*d/(8*L)
    n[0]+=1;n[1]+=np.isfinite(hi);n[2]+=(rr<1);  assert not(rr<1 and np.isfinite(hi) and hi>1/(1-rr)*1.0001)
P('   random scan, b_c=5: %d geometries, %d have an upper edge below s12, %d satisfy 5 sqrt(E2E3) d < 8 E1 L'%tuple(n))
# hoop test along straight/deflected paths: min over time of (enclosing radius)/(2*invariant mass), c.m. frame of the subset
def hoop(sig,E,d,L,cap=None):
    a=2*np.arctan(4*E[0]*sig/d);a1=2*np.arctan(4*E[1]*sig/d);x3=D(1,E[0],d,L);res={}
    n1=lambda t:np.array([d-(np.sin(a1)*t if t>0 else 0),-t*(np.cos(a1) if t>0 else 1)])
    n2=lambda t:np.array([np.sin(a)*t if t>0 else 0,t*(np.cos(a) if t>0 else 1)])
    n3=lambda t:np.array([x3,2*L-t])
    pos=(n1,n2,n3)
    mom=lambda i,t:sig*E[i]*np.array([1,*[(0,-1),(0,1),(0,-1)][i]]) if t<=0 or i==2 else sig*E[i]*np.array([1,*((-np.sin(a1),-np.cos(a1)) if i==0 else(np.sin(a),np.cos(a)))])
    for S in((0,1),(1,2),(0,1,2)):
        best=np.inf
        for t in np.concatenate([np.linspace(-3*d,3*L,6001),np.linspace(-5,5,401),np.linspace(L-40,L+40,1601)]):
            p=sum(mom(i,t) for i in S);M=np.sqrt(max(p[0]**2-p[1]**2-p[2]**2,0));
            if M==0:continue
            v=p[1:]/p[0];ga=p[0]/M;c=sum(E[i]*pos[i](t) for i in S)/sum(E[i] for i in S);vh=v/(np.linalg.norm(v)+1e-300)
            R=0
            for i in S:                                    # event distances in the c.m. frame: simultaneous in that frame
                q=pos[i](t)-c;vel=(pos[i](t+1e-4)-pos[i](t-1e-4))/2e-4
                dt=(v@q)/(1-v@vel);q=q+vel*dt              # move along its path until simultaneous
                par=q@vh;perp=q-par*vh;R=max(R,np.hypot(ga*(par-np.linalg.norm(v)*dt),np.linalg.norm(perp)))
            best=min(best,R/(2*M))
        res[tuple(i+1 for i in S)]=round(float(best),3)
    return res
P('   hoop ratio R/(2M); values <1 mean "trapping expected"')
for sig in(.8,1.,1.05,1.2,1.5,2,5,20):P('   s^2=%-5g offset %.1f = %.2f x (5 s^2E) ; hoop %s'%(sig,abs(D(sig,1,100,1000)-D(1,1,100,1000)),abs(D(sig,1,100,1000)-D(1,1,100,1000))/(5*sig),hoop(sig,(1,1,1),100.,1000.)))
P('   tidal factors of beam 2 at beam 3, d=100,L=1000: radial 1+0.8s^2, tangential 1-0.8s^2 : zero at s^2 = %.3f'%(100**2/8/1000))
# ---------- 4. axisymmetric version: hollow shell (beam 2, radius d, width w, sin^2 profile) + axial beams 1,3 ----------
prof=lambda n=4001:np.linspace(-.5,.5,n)
def axi(sig,E1,E2,E3,d,w,L,w3,m=4001):                     # max over R of 16 m2(R) m3(R)/R^2 ; >=1 <=> axisymmetric marginal surface
    x=prof(m);wt=np.cos(np.pi*x)**2;wt/=wt.sum();rho=d+w*x
    rf=np.abs(rho-L*np.tan(2*np.arctan(4*E1*sig/rho)));i=np.argsort(rf);rf=rf[i];m2=sig*E2*np.cumsum(wt[i])
    m3=sig*E3*np.minimum(1,(rf/w3)**2);return (16*m2*m3/np.maximum(rf,1e-9)**2).max()
P('4. axisymmetric arrangement: beam 1 on the axis bends the shell to the axis at distance L=d^2/8E1')
for E1,E2,E3,d,w,w3 in((1,1,1,100,1.,1.),(1,1,1,20,1.,1.),(1,1,1,10,.6,1.),(1,1,1,1000,2.,1.),(1,1,100,1000,2.,4.)):
    L=d/np.tan(2*np.arctan(4*E1/d));g=np.linspace(.3,3,27001);v=np.array([axi(q,E1,E2,E3,d,w,L,w3,801) for q in g[::10]]);q=g[::10][v>=1]
    if len(q)<2:g=np.linspace(.98,1.02,4001);v=np.array([axi(k,E1,E2,E3,d,w,L,w3,801) for k in g]);q=g[v>=1]
    contiguous=np.allclose(np.diff(q),q[1]-q[0]);rr=4*np.sqrt(E2*E3)/d
    P('   E=(%g,%g,%g) d=%g w=%g L=%.0f: trapped for s^2 in [%.4f,%.4f] one interval=%s ; thin-shell formula [%.4f,%.4f] ; shell+beam 1 trap from s^2=%.2f'%(E1,E2,E3,d,w,L,q[0],q[-1],contiguous,1/(1+rr),1/(1-rr),d/4/np.sqrt(E1*E2)))
assert axi(1.2,1,1,1,100,1.,100/np.tan(2*np.arctan(.04)),1.)<1
P('   ratio 16 m2 m3/R^2 for d=100: ',{q:round(float(axi(q,1,1,1,100,1.,100/np.tan(2*np.arctan(.04)),1.)),3) for q in(.8,.9,1,1.1,1.2,1.5,3,10)})
# ---------- 5. data on one vertex cone without focal points ----------
P('5. first cone: no focal point behind a disc beam iff w^2 > 4 E U ; behind the shell iff d w > 2 E2 U2')
for name,E1,E2,d,w,w1,smax in(('A',1,1,100,2.,40.,1.2),('B',1,1,1000,2.,400.,1.2)):
    V1=w1**2/(4*E1*smax);U2=d*w/(2*E2*smax);N=V1*U2/d**2
    P('   arrangement %s d=%g w=%g w1=%g: V1<%.1f U2<%.1f, U2V1/d^2 can reach %.2f (needs >1)'%(name,d,w,w1,V1,U2,N))
P('   narrow beams w<3E at distance 100E: U2V1/(d/2)^2 <= %.2e (needs >1)'%((9/4)**2/50**2))
g=np.arange(.99,1.01,2e-5);L0=1000/np.tan(2*np.arctan(.004));v=np.array([axi(k,1,1,1,1000,2.,L0,1.,801) for k in g]);q=g[v>=1]
P('6. arrangement B fine grid: window [%.5f,%.5f]; 16m2m3/R^2 at s^2=.8,.99,1.01,1.2,1.5,2:'%(q[0],q[-1]),[round(float(axi(k,1,1,1,1000,2.,L0,1.)),5) for k in(.8,.99,1.01,1.2,1.5,2)])
