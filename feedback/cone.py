"""mu, zeta on the past cone of the accumulation point, by backward ray tracing. Usage: cone.py tag"""
import sys,json,numpy as np
from scipy.interpolate import CubicSpline,interp1d
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from evo import *
tag=sys.argv[1];o=Ops(int(tag.split('_')[0]));z=np.load(f'crit_run_{tag}.npz');U,RR,H=z['u'],z['R'],z['H']
pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0])
e=ex[3:8]; r=np.diff(e); q=(r[1:]/r[:-1]); print('ratios',q,'Delta',-2*np.log(q)); Dl=3.4453
i=6; rho=np.exp(-Dl/2); us=ex[i]+(ex[i]-ex[i-1])*rho/(1-rho); print('u*',us)
geo=[o.geo(h) for h in H]; GB=[x[2] for x in geo]; C=[o.C@x for x in GB]
def cheb(c,x): return np.cos(np.arccos(np.clip(2*x-1,-1,1))*np.arange(o.N))@c
def gb(u,r):
    i=min(max(np.searchsorted(U,u)-1,0),len(U)-2); f=(u-U[i])/(U[i+1]-U[i])
    return (1-f)*cheb(C[i],min(r/RR[i],1))+f*cheb(C[i+1],min(r/RR[i+1],1))
out={}
for fac in (0.7,1.0,1.5):                                   # backward tracing converges to the cone: test independence of the start
    T1=-np.log(us-ex[6]); T=np.linspace(-np.log(us-1.0),T1,1500)
    s=solve_ivp(lambda t,y:[-(np.exp(-t))/2*gb(us-np.exp(-t),np.exp(y[0]))/np.exp(y[0])],[T1,T[0]],[np.log(fac*2*np.exp(-T1))],t_eval=T[::-1],max_step=0.02,rtol=1e-7)
    lr=s.y[0][::-1]; t=-lr; mu=[];ph=[];kap=[]
    for tt,l in zip(T,lr):
        u=us-np.exp(-tt); i=min(max(np.searchsorted(U,u)-1,0),len(U)-2); f=(u-U[i])/(U[i+1]-U[i])
        val=[]
        for j in (i,i+1):
            x=min(np.exp(l)/RR[j],1); b,gg,gg2=geo[j]; val.append((1-cheb(o.C@gg2,x)/cheb(o.C@gg,x),cheb(o.C@(o.A@H[j]),x)))
        mu.append((1-f)*val[0][0]+f*val[1][0]);ph.append((1-f)*val[0][1]+f*val[1][1])
    mu,ph=np.array(mu),np.array(ph); ze=np.gradient(ph,t); k=mu/(1-mu); Q=lambda y,m:np.trapezoid(y[m],t[m])/(t[m][-1]-t[m][0])
    print('start factor',fac,'r_cone/(u*-u) range',(np.exp(lr+T)[300:]).min(),(np.exp(lr+T)[300:]).max())
    for a in np.arange(t[-1]-0.6-Dl/2*3,t[-1]-0.5,Dl/2)[:3]:
        m=(t>=a)&(t<=a+Dl/2); lk=-np.log(1-mu[m]); print('  window t0=%.2f: <mu/(1-mu)>=%.4f <zeta^2>=%.4f <mu>=%.4f mu range %.3f..%.3f max|zeta|=%.3f'%(a,Q(k,m),Q(ze**2,m),Q(mu,m),mu[m].min(),mu[m].max(),abs(ze[m]).max()))
    out[str(fac)]=np.array([t,mu,ze,ph]).tolist()
json.dump(out,open(f'cone_{tag}.json','w'))
