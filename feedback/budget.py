"""Budget of the growth rate on the past cone: d eta_c/dT = A + B + C with
A = (g-gb)(eta-etabar)/(2r) tau   (local blueshift term),  B = (dg-dgb) theta/(2r) tau,  C = (dgb/2) h' tau,  tau = u*-u.
eta = difference of runs at p* +- dp. Usage: budget.py tag dp"""
import sys,json,numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from evo import *
tag=sys.argv[1];dp=float(sys.argv[2]);N,w,R0=tag.split('_');N=int(N);w=float(w);R0=float(R0);o=Ops(N);LAM=2.674;Dl=3.4453
def run(p):
    out,L,S=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=1e-6,store=5)
    return np.array([s[0] for s in S]),np.array([s[1] for s in S]),np.array([s[2] for s in S])
def prof(S,u,r):                         # h, phi, g, gb, h' at (u,r); linear in u between snapshots
    U,RR,H=S;i=min(max(np.searchsorted(U,u)-1,0),len(U)-2);f=(u-U[i])/(U[i+1]-U[i]);v=[]
    for j in (i,i+1):
        b,g,gb=o.geo(H[j]);x=[min(r/RR[j],1)];v.append(np.array([o.ev(H[j],x)[0],o.ev(o.A@H[j],x)[0],o.ev(g,x)[0],o.ev(gb,x)[0],o.ev(o.D@H[j],x)[0]/RR[j]]))
    return (1-f)*v[0]+f*v[1]
if __name__=='__main__':
    z=np.load(f'crit_run_{tag}.npz');U,H=z['u'],z['H'];ps=float(np.load(f'crit_{tag}.npz')['a'])
    pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
    v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0]);rho=np.exp(-Dl/2);us=ex[6]+(ex[6]-ex[5])*rho/(1-rho)
    t,mu,ze,ph=np.array(json.load(open(f'cone_{tag}.json'))['1.0']);T=np.linspace(-np.log(us-1.0),-np.log(us-ex[6]),1500)
    with Pool(2) as P: Sm,Sp=P.map(run,[ps-dp,ps+dp])
    Tk=np.arange(2.0,min(T[-1],6.2),0.004);rows=[]
    for tk in Tk:
        u=us-np.exp(-tk);r=np.exp(-np.interp(tk,T,t));a=prof(Sp,u,r);b=prof(Sm,u,r);d=(a-b)/(2*dp);m=(a+b)/2;tau=us-u
        h,phi,gg,gb,hp=m;eta,etab,dg,dgb,_=d
        rows.append((eta,(gg-gb)*(eta-etab)/(2*r)*tau,(dg-dgb)*(h-phi)/(2*r)*tau,dgb/2*hp*tau,(gg-gb)/gb,gb*tau/(2*r),np.abs(a-b).max()))
    R=np.array(rows);e=np.exp(-LAM*Tk);et=R[:,0]*e;de=np.gradient(R[:,0],Tk)
    print('closure: rms(d eta/dT - (A+B+C)) / rms(d eta/dT) =',np.sqrt(np.mean(((de-R[:,1:4].sum(1))*e)**2)/np.mean((de*e)**2)),' max nonlinear difference',R[:,6].max())
    for T0 in np.arange(2.3,Tk[-1]-Dl/2,Dl/4):
        m=(Tk>=T0)&(Tk<T0+Dl/2);I=lambda y:np.trapezoid(y[m],Tk[m]);n=I(et**2)
        print('window T=%.2f..%.2f: rate budget  A(local) %.3f  B %.3f  C %.3f  sum %.3f | direct %.3f | <mu/(1-mu)>_cone %.3f  gb tau/(2r) %.3f'%(T0,T0+Dl/2,*(I(et*R[:,k]*e)/n for k in (1,2,3)),sum(I(et*R[:,k]*e)/n for k in (1,2,3)),LAM+0.5*(et[m][-1]**2-et[m][0]**2)/n,I(R[:,4])/(Dl/2),I(R[:,5])/(Dl/2)))
