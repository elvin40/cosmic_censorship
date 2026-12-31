"""theta on the past cone of the accumulation point, and max mu inside the cone and in the whole domain. Usage: interior.py tag  (after cone.py)"""
import sys,json,numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from evo import *
tag=sys.argv[1];o=Ops(int(tag.split('_')[0]));z=np.load(f'crit_run_{tag}.npz');U,RR,H=z['u'],z['R'],z['H']
pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0])
Dl=3.4453;rho=np.exp(-Dl/2);us=ex[6]+(ex[6]-ex[5])*rho/(1-rho)          # same u* as cone.py
t,mu,ze,ph=np.array(json.load(open(f'cone_{tag}.json'))['1.0']);T1=-np.log(us-ex[6]);T=np.linspace(-np.log(us-1.0),T1,1500)
xf=np.linspace(0,1,2001);rows=[]
for j in range(len(U)):
    Tj=-np.log(us-U[j]) if U[j]<us else np.inf
    if not T[0]<=Tj<=T[-1]: continue
    rc=np.exp(-np.interp(Tj,T,t));xc=rc/RR[j]
    if xc>1: continue
    b,gg,gb=o.geo(H[j]);m=1-gb/gg;mf=o.ev(m,xf)
    rows.append((np.interp(Tj,T,t),o.ev(o.x*b,[xc])[0],o.ev(m,[xc])[0],mf[xf<=xc].max(),mf.max(),np.interp(Tj,T,ze),1/xc))
a=np.array(rows);tt=a[:,0];Q=lambda y,m:np.trapezoid(y[m],tt[m])/(tt[m][-1]-tt[m][0])
print('snapshots on cone',len(a),'t range',tt[0],tt[-1])
for t0 in np.arange(tt[-1]-0.6-Dl/2*3,tt[-1]-0.5,Dl/2)[:3]:
    m=(tt>=t0)&(tt<=t0+Dl/2);th=a[:,1]
    print('window t0=%.2f: <theta^2>=%.4f <1/theta^2>^-1=%.4f theta range %.3f..%.3f <zeta*theta>=%.4f <mu/(1-mu)>=%.4f max mu inside cone %.4f, whole domain %.4f (domain/cone radius %.2f..%.2f)'%(
        t0,Q(th**2,m),1/Q(1/np.maximum(th**2,1e-12),m),th[m].min(),th[m].max(),Q(a[:,5]*th,m),Q(a[:,2]/(1-a[:,2]),m),a[m,3].max(),a[m,4].max(),a[m,6].min(),a[m,6].max()))
print('per snapshot (every 25th): t, r_max/r_cone, max mu, mu at cone')
for j in range(0,len(U),1):
    Tj=-np.log(us-U[j]) if U[j]<us else np.inf
    if not T[0]<=Tj<=T[-1] or j%25: continue
    xc=np.exp(-np.interp(Tj,T,t))/RR[j];b,gg,gb=o.geo(H[j]);mf=o.ev(1-gb/gg,xf);i=mf.argmax()
    print('  %.2f %.3f %.4f %.4f'%(np.interp(Tj,T,t),xf[i]/xc,mf[i],o.ev(1-gb/gg,[xc])[0]))
