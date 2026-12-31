"""Control K=1/3: the same construction on the closed-form background (profile from the loader of cone_uniform). usage: LAB=6 k13.py"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../core_reflection']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from label import CN as CN0,CASES; CASES['K13']='K13 80 8 10 .05'; c0=CN0('K13')
h0=c0.s.hs[0]-c0.s.hs[0][0]; x0=c0.s.x; rate=c0.s.f[0]; sys.path[:0]=[D]
import margins as M, resp, base; from margins import *; import full; from numpy.polynomial import chebyshev as Ch
z=np.sqrt(np.maximum(x0,0)); I=x0<=1+1e-12; P=np.polynomial.Chebyshev.fit(x0[I],h0[I],24,domain=[0,1]); print('fit error of the profile %.1e'%abs(P(x0[I])-h0[I]).max(),'| h_t constant in x: spread %.1e, value %.4f'%(np.ptp(rate[I]),rate[I].mean()))
class K:
    def __init__(c,n=400,H=3.44):
        s=c.s=BGs(); s.o=o=full.S(9,30,12,.05,X1=1.); s.x=o.x; s.nx=o.nx; c.n=n; c.H=H; h=P(o.x); c.at=lambda q:np.tile(h,(len(np.atleast_1d(q)),1)); s.hs=c.at(np.arange(n+1)); s.f=o.rhs(s.hs); s.th,s.G,s.B=o.fields(s.hs); s.Th=np.eye(s.nx)-o.A; s.mean=o.A[-1]; c.sg0=1.; c.rc=np.full(n+1,s.B[0,0]); s.Gam=lambda i:o.I@((2*s.th[i]*o.xi)[:,None]*s.Th); c.tag='K13_%d'%n; c.J=o.A; c.i0=0; s.kap=(s.G[0]/s.B[0]-1)[-1]
    ph=lambda c,d:0
    def step(c,i):
        if not hasattr(c,'E'): c.E=expm(c.H/c.n*c.s.o.rhs(c.s.hs[:1],True)[1][0])
        return c.E
    Rm=St.Rm; setN=St.setN
c=K(); resp.bgrd=lambda nm,ref: c
i,R,w=traj(c); print('rho_c %.4f'%c.rc[0],'kappa %.4f'%c.s.kap,'rates',np.round(np.log(abs(w))/c.H,4),'(shift 1-kappa = %.4f)'%(1-c.s.kap))
for st in (0,):
    o=G('K13',3.,1,st,gam=GAM); F=o.F; n=o.n; a=[np.arange(o.I[j],o.K) for j in range(n+1)]; mm=np.array([(F['m'][j,a[j]]/abs(F['m'][j]).max()).min() for j in range(n+1)])
    print('x_i %.3f'%o.xi[0],'label coefficient at start %.3g'%o.cc[0],'min m* on x>=x_i, relative: %.3g'%mm.min(),'| growth rate of m*(1) over H: %.4f (needed > 1)'%(np.log(abs(F['m'][n,-1]/F['m'][0,-1]))/o.H+o.lam),'| sign of m*(1) at the ends',np.sign(F['m'][0,-1]),np.sign(F['m'][n,-1]))
    print('m[V]=theta^2-kappa^2 (up to a positive factor): sign changes of m[V] on (0,1]: %d'%(np.diff(np.sign(F['mV'][0]))!=0).sum())
    if o.ok:
        q=KR(o); r=widths(o,q,.05,beta=.5); print('widths: ','outer %.3f core %.3f rate bound %.3f'%(r['out'],r['cor'],r['rate']) if r['ok'] else 'unbounded at t=%.2f'%r['t'],'return defect',defect(o,.5,.05))
