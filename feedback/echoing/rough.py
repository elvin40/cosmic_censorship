"""Rough part at the cone: sup over one period of |w| at xi=20..20+P, times exp(<a> xi). Zero for an interior that is smooth at the cone. sup|w| overall. Threshold center function as control."""
from rates import *
def rr(S):
    a=cone(S)['a'].mean(); s=slice_(S,0,1e-60); w=dd(s['h'],s['xi']); k=(s['xi']>12)&(s['xi']<12+S['P']); return a,abs(w).max(),(abs(w)*np.exp(a*s['xi']))[k].max()
if __name__=='__main__':
    R=[]
    for s in range(36):
        P,c=center_of(s,480); r=rr(march(c,P,L=40.)); R.append(r)
    R=np.array(R); print('36 alternating interiors: rough amplitude min %.3f max %.3f; ratio to sup|w| min %.3f'%(R[:,2].min(),R[:,2].max(),(R[:,2]/R[:,1]).min()))
    import importlib; sys.path.insert(0,'../floquet_count'); c=importlib.import_module('common'); B,St=c.bgrun(c.TAGS[0],128,Tend=8.); T=np.array([-np.log(B.us-s[0]) for s in St]); f=np.array([s[2][0] for s in St]); H=P0/2
    for n in (480,960,1920):
        U=np.arange(n)*P0/n; k=CubicSpline(T,f); g=lambda u:.5*(k(4.+u)-k(4.+u+H)); print('threshold',n,rr(march(np.r_[g(U[:n//2]),-g(U[:n//2])],P0,L=40.)))
