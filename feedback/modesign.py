"""Sign pattern of the growing mode inside the past cone: difference of runs at p* +- dp at equal u. Usage: modesign.py tag dp  (after cone.py)"""
import sys,json,numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from evo import *
tag=sys.argv[1];dp=float(sys.argv[2]);N,w,R0=tag.split('_');N=int(N);w=float(w);R0=float(R0);o=Ops(N)
def run(p):
    out,L,S=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=1e-6,store=20)
    return np.array([s[0] for s in S]),np.array([s[1] for s in S]),np.array([s[2] for s in S])
def prof(S,u,r):                         # mu, phi, h at time u on radii r (linear in u between snapshots)
    U,RR,H=S;i=min(max(np.searchsorted(U,u)-1,0),len(U)-2);f=(u-U[i])/(U[i+1]-U[i]);v=[]
    for j in (i,i+1):
        b,g,gb=o.geo(H[j]);x=np.minimum(r/RR[j],1);v.append(np.array([o.ev(1-gb/g,x),o.ev(o.A@H[j],x),o.ev(H[j],x)]))
    return (1-f)*v[0]+f*v[1]
if __name__=='__main__':
    z=np.load(f'crit_run_{tag}.npz');U,H=z['u'],z['H'];ps=float(np.load(f'crit_{tag}.npz')['a'])
    pc=CubicSpline(U,H[:,0]);du=pc.derivative();g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
    v=du(g);ex=np.array([brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0])
    Dl=3.4453;rho=np.exp(-Dl/2);us=ex[6]+(ex[6]-ex[5])*rho/(1-rho)
    t,mu,ze,ph=np.array(json.load(open(f'cone_{tag}.json'))['1.0']);T=np.linspace(-np.log(us-1.0),-np.log(us-ex[6]),1500)
    with Pool(2) as P: Sm,Sp=P.map(run,[ps-dp,ps+dp])
    xs=np.linspace(0.02,1,50);out=[]
    print('T   max|d mu|  frac(d mu>0)  frac(d m>0)  frac(d phi>0)  frac(d h>0)   [fractions over 0.02<r/r_cone<1]')
    for Tk in np.arange(2.0,T[-1],Dl/16):
        u=us-np.exp(-Tk)
        if u>min(Sm[0][-1],Sp[0][-1]): break
        r=np.exp(-np.interp(Tk,T,t))*xs;d=prof(Sp,u,r)-prof(Sm,u,r);a=np.abs(d[0]).max()
        if a>0.05: break
        print('%.2f %.2e   %.2f   %.2f   %.2f   %.2f'%(Tk,a,(d[0]>0).mean(),(d[0]*r>0).mean(),(d[1]>0).mean(),(d[2]>0).mean()));out.append([Tk,*d[0].tolist()])
    json.dump(out,open(f'modesign_{tag}_{dp}.json','w'))
