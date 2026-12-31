import sys
from modes import *
f=sys.argv[1]; K=int(sys.argv[2]); s,u=mk_(f,K); u,_,_=Two(K,ln=s.ln,xm=s.xm).newton(u,verb=False); H=u[-1]
for z in [complex(q) for q in sys.argv[3:]]:
    z=z.real+1j*z.imag*np.pi/H
    try: r,st,sm=root(s,u,z,20); print(f,K,'start',np.round(z,3),'->',np.round(r,6),'freq/(pi/H) %.4f'%(r.imag*H/np.pi),'step %.0e smin %.1e'%(st,sm),flush=True)
    except Exception as e: print(repr(e)[:80])
