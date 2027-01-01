"""C = |b(v)|/min_c int|b||v-cV_x| (Proposition 2) from my flow. usage: overlap.py NAME N"""
from lib import *
nm,N=sys.argv[1],int(sys.argv[2]); b=get(nm,N); tx=.75; fx=b.bg((b.tf+tx)/b.H); Fx=Fr(b,fx,W(fx,2)); B0=Fx.r*Fx.ax(fx['hx'])
for te in (-2.,-1.):
    f=b.bg((b.tf+te)/b.H); B=prop(b,te,tx,nm,N).T@B0; v=prop(b,tx-b.H,te,nm,N)@fx['hx']; V=f['Vx']; m=abs(B*V); j=m>1e-14*m.max(); r=v[j]/V[j]; o=np.argsort(r); c=np.cumsum(m[j][o]); z=v-r[o][np.searchsorted(c,c[-1]/2)]*V; print(nm,N,'tau %.1f C %.3f'%(te,abs(B@z)/(abs(B)@abs(z))),flush=True)
