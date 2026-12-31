"""Outcome (collapse +1 / dispersal -1) after adding a bump +-a exp(-((r-r0)/l)^2) to phi of the threshold run. r0, l in cone radii. Usage: bothsigns.py tag N"""
import sys,json,numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from evo import *
tag=sys.argv[1];N=int(sys.argv[2]);o0=Ops(int(tag.split('_')[0]));o=Ops(N);z=np.load(f'crit_run_{tag}.npz');U,RR,H=z['u'],z['R'],z['H']
pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0])
Dl=3.4453;rho=np.exp(-Dl/2);us=ex[6]+(ex[6]-ex[5])*rho/(1-rho)
t,mu,ze,ph=np.array(json.load(open(f'cone_{tag}.json'))['1.0']);T=np.linspace(-np.log(us-1.0),-np.log(us-ex[6]),1500)
j=np.argmin(np.abs(-np.log(us-U)-3.0));rc=np.exp(-np.interp(-np.log(us-U[j]),T,t));R=1.03*rc;h0=o0.ev(H[j],o.x*R/RR[j]);r=o.x*R
def run(a):
    s,l,r0=a;e=np.exp(-((r-r0*rc)/(l*rc))**2);dh=s*e*(1-2*r*(r-r0*rc)/(l*rc)**2)
    out,L,_=evolve(o,h0+dh,R,u=U[j],tol=1e-6,Tmax=40);return out,L[:,2].max()
if __name__=='__main__':
    cases=[(s*a,l,0.3) for l in (0.2,0.1,0.05,0.025) for a in (1e-4,1e-3,1e-2,3e-2,1e-1) for s in (1,-1)]
    with Pool(9) as P: res=P.map(run,cases)
    print('N',N,'snapshot T=%.2f cone radius %.4f; unperturbed outcome'%(-np.log(us-U[j]),rc),run((0,1,0.3)))
    print('  l      a     outcome(+a) outcome(-a)   C1 norm a/l')
    for i in range(0,len(cases),2): print('%.3f %.0e    %+d          %+d          %.2g'%(cases[i][1],cases[i][0],res[i][0],res[i+1][0],cases[i][0]/cases[i][1]))
