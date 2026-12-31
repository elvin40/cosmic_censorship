"""Guesses from the periodic-interior solver of ../echoing/per.py: center function -> h on the (tau,x) grid of dss.Prob."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/../echoing']; sys.dont_write_bytecode=True
from dss import *; import per; from scipy.interpolate import CubicSpline, PchipInterpolator
P0=per.P0
def from_center(p,hc,P,L=16.,mumax=.97,dr=0.):
    """hc: samples of phi(center,U) on one period (n points). Returns packed guess or None. kap=0."""
    S=per.march(hc,P,L=L,mumax=mumax,dr=dr)
    if S is None: return None
    n=S['n']; t=[];H=[]
    for i in range(n):
        s=per.slice_(S,i,1e-6)
        if len(s['x'])<20 or np.diff(s['x']).min()<=0: return None
        t.append(i*S['D']-np.log(s['RC'])); H.append(PchipInterpolator(s['x'],s['h'],extrapolate=True)(p.o.x))
    t=np.array(t);H=np.array(H)
    if np.diff(t).min()<=0: return None                  # interior not resolved
    tt=t[0]+np.arange(p.nt)/p.nt*(P/2 if p.alt else P); ka=dr/P; H=H-ka*t[:,None]; h=CubicSpline(np.r_[t-P,t,t+P],np.r_[H,H,H])(tt); return p.pack(h,1/P,ka)
def thr_center(n):
    os.chdir(HERE+'/../echoing'); sys.path.insert(0,'../floquet_count'); import common as c; B,St=c.bgrun(c.TAGS[0],128,Tend=8.); os.chdir(HERE); T=np.array([-np.log(B.us-s[0]) for s in St]); f=np.array([s[2][0] for s in St]); H=P0/2; k=CubicSpline(T,f)
    U=np.arange(n)*P0/n; g=lambda u:.5*(k(4.+u)-k(4.+u+H)); y=g(U[:n//2]); return np.r_[y,-y]
