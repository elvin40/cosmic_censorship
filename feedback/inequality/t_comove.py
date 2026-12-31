"""Comoving budget at the cone: d(dh_c)/dt = a d(theta) + theta da (no transport term). Constant part of dh fixed by zero growth: use dh_c - (constant) with d/dt pure mode.
k-family: theory A=2/3 k^2, B=4/3 k^2. Also min w >= 0 for the k-family."""
import sys; from t_kfam import bg; from sim import *
def lingeo(G,h): q=G.geo(h); return q['th'][-1].real,q['th'][-1].imag/EPS,q['a'].real,q['a'].imag/EPS,abs(q['w'].imag).max()/EPS
for k2 in (.01,.05,.2):
    G=Grid(min(12/k2,400)+40,.05); h,B=bg(k2,G); eta=np.exp(-((G.xi-1)/.6)**2)*G.xi; L=G.run(h+1j*EPS*eta,min(3/k2,70),store=10**9); z=lingeo(G,L[-1][2]); r=z[2]*z[1]+z[0]*z[3]
    w=(G.D@h)[G.xi<G.xi[-1]-5]; print('k2=%.2f share of a*dtheta %.4f, share of theta*da %.4f (theory 1/3, 2/3 at k=0); min w %.2e'%(k2,z[2]*z[1]/r,z[0]*z[3]/r,w.min()),flush=True)
sys.path.insert(0,'../delay_direction'); from spectrum import bgrun,state,HE
for tag in ('200_0.35_3.0','200_0.6_3.5'):
    B,S=bgrun(tag,128,9.5); G=Grid(26,.004); C,h,R,u,Tb=state(B,S,4.0,96); h=C.o.ev(h,G.x)
    L=G.run(h+1j*EPS*G.x**2,2.9*HE,store=4); t=np.array([l[0] for l in L]); Z=np.array([lingeo(G,l[2]) for l in L]); lam=2.67
    f=(Z[:,2]*Z[:,1]+Z[:,0]*Z[:,3]); dh=np.array([l[2][-1].imag/EPS for l in L]); m=t>=1.9*HE; e=np.exp(-lam*t)
    # remove the constant (field shift): choose c so that dh+c changes sign with factor -e^{lam HE} over one half echo
    i=np.argmin(abs(t-1.9*HE)); q=np.exp(lam*(t[-1]-t[i])); c=-(dh[-1]+q*dh[i])/(1+q); y=(dh+c)*e
    for p in (1.5,2,4):
        W=np.abs(y/abs(y).max())**(p-1)*np.sign(y); I=lambda v:np.trapezoid((W*v)[m],t[m]); n=I(y)
        print(tag,'p=%.1f comoving budget: a*dtheta %.3f, theta*da %.3f, sum %.3f'%(p,I(Z[:,2]*Z[:,1]*e)/n,I(Z[:,0]*Z[:,3]*e)/n,I(f*e)/n),flush=True)
