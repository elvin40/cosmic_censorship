"""Near-threshold analysis. (1) curvature scaling of subcritical runs, (2) echo period at the center, (3) mu and zeta on the past cone of the
accumulation point, (4) growth of differences. Usage: analyze.py N w R0 tol"""
import sys,json,numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq,least_squares
from evo import *
N=int(sys.argv[1]);w,R0,tol=map(float,sys.argv[2:5]);o=Ops(N);tag=f'{N}_{w}_{R0}'
d=np.load(f'crit_{tag}.npz');ps=0.5*(d['a']+d['b'])
def run(a):
    p,st=a; out,L,S=evolve(o,gauss(R0*o.x,p,w=w),R0,tol=tol,store=st)
    U=np.array([s[0] for s in S]);RR=np.array([s[1] for s in S]);H=np.array([s[2] for s in S])
    curv=np.abs((H@o.B[0]))/RR                       # theta/r at the center = d phi/dr
    return p,out,U,RR,H,curv
if __name__=='__main__':
    res={}
    with Pool(9) as P:
        dps=ps*10**np.arange(-2.,-11.6,-0.2)
        R=P.map(run,[(ps-q,20) for q in dps],1); x=np.log(dps); y=np.log([r[5].max() for r in R])
        ok=[r[1]==-1 for r in R]; x,y=x[ok],y[ok]
        f=lambda c:c[0]-c[1]*x+c[2]*np.sin(2*np.pi*x/c[3]+c[4])-y
        best=min((least_squares(f,[y.mean()+.374*x.mean(),.374,.1,4.6,ph]) for ph in range(6)),key=lambda s:s.cost)
        print('curvature scaling exponent',best.x[1],'wiggle period in ln|p-p*|',best.x[3],'-> Delta=2*gam*period',2*best.x[1]*best.x[3],'rms',np.sqrt(2*best.cost/len(x)))
        res['gamma']=best.x[1];res['Delta_from_wiggle']=2*best.x[1]*best.x[3];res['scaling_x']=x.tolist();res['scaling_y']=y.tolist()
    np.savez(f'crit_run_{tag}.npz',**dict(zip(('p','out','u','R','H','curv'),run((float(d['a']),20)))))
    json.dump(res,open(f'analysis_{tag}.json','w'))
    z=np.load(f'crit_run_{tag}.npz');U,RR,H=z['u'],z['R'],z['H']
    pc=CubicSpline(U,H[:,0]); du=pc.derivative(); g=np.concatenate([np.linspace(U[i],U[i+1],5)[:-1] for i in range(len(U)-1)])
    v=du(g); ex=[brentq(du,g[i],g[i+1]) for i in range(len(g)-1) if v[i]*v[i+1]<0]; ex=np.array(ex); vals=pc(ex)
    print('extrema of phi_c: u',ex,'\n phi',vals)
