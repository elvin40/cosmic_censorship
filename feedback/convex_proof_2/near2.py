"""As near.py, for data close to the second echoing solution (three growing modes, rates 2.877,1.761,1.113).
(a) three-parameter family of LEAD.md at and around the end point (1.9444,1.8322); (b) the cone t=tau of the converged second solution, x=v/v_C in [0,1], extended smoothly beyond x=1.
Amplitude tuned to the threshold, then s=(1-eps)s*. The K column shows how long the solution follows the echoing state."""
from near import *
from scipy.interpolate import CubicSpline
def fam(i,j,n=8.):
    x,y=np.array([i,j])/n*np.sqrt(2);r2=x*x+y*y;w=np.array([1-r2/2,x*np.sqrt(1-r2/4),y*np.sqrt(1-r2/4)]);w/=np.linalg.norm(w)
    def f(r):
        e=np.exp(-r*r/2);F=[e,(r*r-1.5)*e*.8,(r**4/2-2.5*r*r+15/8)*e*.6];D=[-r*e,.8*e*(2*r-r*(r*r-1.5)),.6*e*(2*r**3-5*r-r*(r**4/2-2.5*r*r+15/8))];return sum(c*(a+r*b) for c,a,b in zip(w,F,D))
    return f
def echo(tau):
    z=np.load('echo.npz');x=z['x'];C=CubicSpline(x,z['h'][int(tau)]);h1,d1=float(C(1.)),float(C(1.,1));return lambda r:np.where(r<=1,C(np.minimum(r,1.)),h1+d1*(r-1)*np.exp(-2*(r-1)**2))
if __name__=='__main__':
    if sys.argv[1]=='make':
        sys.path[:0]=['../second'];import os;os.chdir('../second');from load import load,sample
        s,u=load('sol/second_K64.npz');x=np.linspace(0,1,1201)**1.;h=sample(s,u,x)[0];k=np.linspace(0,h.shape[0],8,endpoint=False).astype(int);np.savez('../convex_proof_2/echo.npz',x=x,h=h[k]);sys.exit()
    M,q=int(sys.argv[1]),int(sys.argv[2]);N=M*q+1;B=tents(M,q);E=list(map(float,sys.argv[3].split(',')))
    L=[('echo%d'%t,2.,echo(t)) for t in (6,1,3)]+[('fam%.4f_%.4f'%p,7.,fam(*p)) for p in ((1.9444,1.8322),(1.9448,1.8328),(1.9444,1.8312),(1.9444,1.8332),(1.9434,1.8322),(1.9454,1.8322))]
    for nm,R,f in L:
        try: c=centre(R,f)
        except Exception as x: print(nm,'centre failed',repr(x)[:80],flush=True);continue
        for e in E:
            v=dn.grid(R,N,c,.3*e**(1/2.87742),.7);h=f(v+1e-300);t=EL.thr(v,h,1e-13);h=h*t*(1-e);r=dn.run(v,h);p=np.nanargmax(r[2]);s=e**(1/2.87742)
            J=np.unique(np.searchsorted(v,[c+x*s for x in (-10,-3,-1,-.3,0,.3,1,3,10)]+[R]).clip(q*4,N-1));analyse(v,h,B,q,J,'%s eps %.0e N %d v* %.5f thr amp %.6f Kmax %.3f at %.5f'%(nm,e,N,c,t,r[2][p],v[p]))
