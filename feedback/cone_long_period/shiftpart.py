"""Shift component of the leading mode: psi = psi_hat + c V. Prints c*max|N[V] x0/x|/e over x<x0 (e=JN(x0) at fixed label), L=log(1/x0), and the same divided by L. usage: shiftpart.py states deltas"""
from quot import *
for nm in sys.argv[1].split(','):
    ds=[float(v) for v in sys.argv[2].split(',')]; c=QN(nm,ds); o=[]
    for d in ds:
        x0=1.7*c.rc(c.t0[d]); V=c.V[d]; g=np.geomspace(.005*x0,x0,200); W=c.s.o.ev(g)@c.N0[d]*(x0/g)[:,None]; v=W@V; G=v@W/(v@v); w,U=np.linalg.eig(c.S[d]); q=U[:,w.real.argmax()].real; r=c.N0[d]@q; s=np.sign(c.mean@r); e=s*(c.s.o.ev(np.array([x0]))@c.J@r)[0]; eh=s*(c.s.o.ev(np.array([x0]))@c.J@(c.N0[d]@(q-V*(G@q))))[0]; k=s*(G@q)/e; o.append('d %.1f: L %.3f c*N[V] in [%.3f,%.3f], per L [%.3f,%.3f], e_hat/e %.3f'%(d,-np.log(x0),(k*v).min(),(k*v).max(),(k*v).min()/-np.log(x0),(k*v).max()/-np.log(x0),eh/e))
    print(nm,'H %.4f'%c.H,'\n   '+'\n   '.join(o),flush=True)
