"""Lines for the race test and the gap test. name -> (R, f(r), Rin): Rin = radius of the subdomain whose threshold is the naked amplitude s0 (None: whole domain)."""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D+'/../analytic',D+'/../pairing',D+'/../review_scan']
import numpy as np,dn,ev_lines as EL
from scipy.interpolate import CubicSpline,interp1d
from css import interior
G=EL.G
def slc(n,j):
    """time slice of the exact echoing solution n, rescaled to cone radius 1, smooth cutoff outside: h0 = h for r<=1, continued by h(1)+h'(1)(r-1)exp(-2(r-1)^2)"""
    z=np.load(D+'/out/sol%d.npz'%n);C=CubicSpline(z['x'],z['f'][0][j]);a,b=float(C(1.)),float(C(1.,1));return lambda r:np.where(r<=1,C(np.minimum(r,1.)),a+b*(r-1)*np.exp(-2*(r-1)**2))
def kfam(k2,w=0.):
    """self-similar interior on r<=1 (rough at r=1 for k2<1/3), exterior h=h(1) constant. w>0: h convolved with a Gaussian of width w (even extension), so smooth data"""
    s=interior(k2,1e-9);zc=s.y[3,-1]/2;f=lambda r:s.sol(np.log(np.clip(r*zc,1e-4,np.exp(s.t[-1]))))[0]*np.where(r*zc<1e-4,r*zc/1e-4,1.)
    if not w: return f
    y,wt=np.polynomial.hermite.hermgauss(60);u=np.linspace(-6,6,801);g=np.exp(-u*u);g/=g.sum()
    return lambda r:sum(gi*f(np.abs(np.asarray(r)+w*ui)) for gi,ui in zip(g,u))
def two(q):
    R,Ri=6.5,2.9;v=np.linspace(0,R,1200);hi=G(v+1e-300,1,.3);ho=G(v+1e-300,5,.4);ti=EL.thr(v[v<=Ri],hi[v<=Ri]);to=EL.thr(v,ho);return lambda r:ti*G(r,1,.3)+q*to*G(r,5,.4)
def L():
    d={k:EL.L()[k]+(None,) for k in ('control','pair','inner')}
    for n,js in ((1,(0,70)),(2,(0,60,120)),(3,(0,48))):
        for j in js: d['echo%d_%d'%(n,j)]=(2.,slc(n,j),None)
    d['two1.08_first']=(6.5,two(1.08),None);d['two1.08_inner']=(6.5,two(1.08),2.9)
    for k2 in (.1,.2,.3): d['k%.1f'%k2]=(2.,kfam(k2),None)
    return d
