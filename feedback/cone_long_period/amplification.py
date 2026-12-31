"""Response of the periodic boundary value problem to rounding errors: J d = r with r random of rms 1 at all stages (2 samples), rms of d. usage: amplification.py states"""
from ddsolve import *
rng=np.random.default_rng(1)
for nm in sys.argv[1].split(','):
    s0,h0,H0=load(D0+'/st/'+nm); n=DDSol(s0.ne,s0.k,s0.eps,s0.N,s0.q,s0.sb,s0.br); h,H=start(nm,n); lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); lib_.setshift(ct.c_double(0.))
    dh,dH,r,ex=n.step(h,H,-1.,None,rng.normal(size=(2,n.N,n.q,n.nx))); print(nm,'nx %d N %d | rms(d) for rms(r)=1: %s ; dP: %s'%(n.nx,n.N,' '.join('%.1e'%np.sqrt((e[0]**2).mean()) for e in ex),' '.join('%.1e'%abs(2*e[1]) for e in ex)),flush=True)
