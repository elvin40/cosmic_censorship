"""Weak-field limit, convexity of K-K2 at quartic order. Q(h,h,d,d) = second derivative of K4 at h along d, over 2 K2(d) K2(h). It is symmetric in h and d and quadratic in each, so alternate: d = lowest eigenvector of Hess K(eps h)-H2 against H2, then h = d.
Also exact infimum over h for dust at radius w. Space: n cubic splines in the grid coordinate. Grid clustered at both ends."""
from hsearch import *
from multiprocessing import get_context
def setup(N,n,e=.01,p=1.): v=two(N,e,e,p);B=spl(v,n)[:-1];W=form(v,0*v,B,0*v);return v,B,W
def form(v,h,B,f): return (lambda H:(H+H.T)/2)(B@np.array([grad(v,h+1e-40j*b,f+0j)[1].imag/1e-40 for b in B]).T)
def low(M,W):
    D=1/np.sqrt(np.diag(W));l,U=sl.eigh(M*D[:,None]*D,W*D[:,None]*D,subset_by_index=[0,0]);return l[0],D*U[:,0]
def K2(v,h): t=1e-3/np.ptp(h);return grad(v,t*h,0*v)[0]/t**2
def job(a):
    sd,N,n,e=a;v,B,W=setup(N,n,e);g=np.random.default_rng(sd)
    if sd<4: c=g.normal(size=len(B))*(1 if sd%2 else np.exp(-np.arange(len(B))/4))
    else: c=B.shape[0]*0+np.array([float(i==k) for i in range(len(B)) for k in [int(len(B)*(sd-3)/8)]])
    o=[]
    for t in range(14):
        h=c@B;k=.5*c@W@c;q=.02/np.ptp(h);h=h*q;l,c=low((form(v,h,B,0*v)-W)/(k*q*q),W);o.append(round(float(l),4))
        if t>3 and abs(o[-1]-o[-3])<2e-4 and abs(o[-1]-o[-2])<2e-4: break
    return a,o,h.copy(),(c@B)
def dj(a):
    w,N,n,e=a;v,B,W=setup(N,n,e);i=int(np.searchsorted(v,w));f=0*v;f0=grad(v,0*v,0*v)[2][i];f[i]=1e-4/f0;l,c=low((form(v,0*v,B,f)-form(v,0*v,B,-f))/2e-4,W);h=c@B;return a,2*l*.5,v[i]
if __name__=='__main__':
    with get_context('fork').Pool(5) as p:
        for r in p.imap(job,[(s,N,n,.01) for N,n in ((240,12),(480,12),(480,24),(960,24)) for s in range(10)]):
            print(*r[:2],flush=True)
            if r[0][1]==960: np.savez('alt_%d.npz'%r[0][0],h=r[2],d=r[3])
