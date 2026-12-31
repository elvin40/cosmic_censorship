"""Growth of the difference of two near-threshold solutions, and ray separation at the cone. Usage: growth.py N w R0 tol"""
import sys,json,numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from evo import *
N=int(sys.argv[1]);w,R0,tol=map(float,sys.argv[2:5]);o=Ops(N);tag=f'{N}_{w}_{R0}';d=np.load(f'crit_{tag}.npz');ps=float(d['a'])
def run(p,st=5):
    out,L,S=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=tol,store=20)
    U=np.array([s[0] for s in S]);return CubicSpline(U,[s[2][0] for s in S]),U[-1]
us=float(sys.argv[5]); base,ue=run(ps); res={}
Dl=3.4453
for dp in (1e-5,1e-7,1e-9):
    f,u2=run(ps-dp); f3,u3=run(ps+dp)
    T=np.linspace(0,-np.log(us-min(u2,u3,ue-1e-6)),4000); u=us-np.exp(-T); D=(f3(u)-f(u))/(2*dp)
    m=np.abs(D*dp)<0.05; T,D=T[m],D[m]
    # remove the periodic factor: compare |D| at T and T+Delta/2 (the background changes sign, |D| has period Delta/2)
    A=lambda t:np.interp(t,T,np.abs(D)); 
    env=[np.sqrt(np.mean(A(np.linspace(t,t+Dl/2,400))**2*np.exp(-2*2.67*np.linspace(0,Dl/2,400)))) for t in np.arange(max(1,T[-1]%(Dl/2)),T[-1]-Dl/2+1e-9,Dl/2)]
    tt=np.arange(max(1,T[-1]%(Dl/2)),T[-1]-Dl/2+1e-9,Dl/2); rate=np.diff(np.log(env))/(Dl/2)
    print('dp',dp,'T range',T[0],T[-1],'windows',np.round(tt,2),'rates per unit T',np.round(rate,3)); res[str(dp)]=[tt.tolist(),rate.tolist()]
c=json.load(open(f'cone_{tag}.json')); a=np.array(c['0.7']);b=np.array(c['1.0']);t0=np.array(a[0])
lam=np.log(np.abs(np.array(b[0])-t0)); m=(t0<t0[-1]-0.2)&(lam>-6)
print('ray separation: slope of ln(separation) vs t over one half echo:',[np.round((np.interp(x+Dl/2,t0,lam)-np.interp(x,t0,lam))/(Dl/2),3) for x in np.arange(t0[-1]-.8-Dl/2*3,t0[-1]-.8-Dl/2+.1,Dl/2)],'prediction 1-<mu/(1-mu)>')
json.dump(res,open(f'growth_{tag}.json','w'))
