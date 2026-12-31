# Couplings al for which the n=0 solution (visible for al<0.0688) is smooth on BOTH cones: F(H)=k*pi/2
import sys
from sigma import *
def FH(al,e=1e-5,W=300.,full=False):
    global side
    lo,hi=-0.9,-1.6
    def sd(b):
        r=shoot(b,al,w1=W,sgn=1,e=e); F=r.y[0]; G=r.y[1]
        i=np.argmax(F<=0) if (F<=0).any() else len(F); j=np.argmax(G>0) if (G>0).any() else len(F); return 1 if i<j else -1
    assert sd(lo)<0<sd(hi)
    for _ in range(48):
        m=(lo+hi)/2
        if sd(m)<0: lo=m
        else: hi=m
    r=shoot((lo+hi)/2,al,e=e); return ((lo+hi)/2,r) if full else r.y[0,-1]
for k in (4,5):
    for e in (1e-5,3e-6):
        a,b=(0.03,0.05) if k==4 else (0.05,0.0645)
        s=brentq(lambda al:FH(al,e)-k*pi/2,a,b,xtol=1e-9)
        bb,r=FH(s,e,full=True); f=rhs(s)
        A=[(1-2*s*np.sin(F)**2)/(2-Dq(f(w,[F,M])[0],w,s)) for w,F,M in zip(r.t,*r.y)]
        print('F(H)=%d pi/2: al=%.7f b=%.7f cutoff %g | exterior min A=%.4f, max 2m/r=%.4f, 2m/r at N=%.4f, at H=%.4f; F_w(H)=%.5f'%(k,s,bb,e,min(A),1-min(A),1-A[0],1-A[-1],f(r.t[-1],r.y[:,-1])[0]))
# log test at H: F_w at distance d from H, smooth case vs neighbour
for al in (s,0.03):
    bb,r=FH(al,full=True); f=rhs(al)
    print('al=%.6f F_w at 1+w=1e-2..1e-8:'%al,[round(f(-1+d,r.sol(-1+d))[0],5) for d in (1e-2,1e-4,1e-6,1e-8)],' log slope expected',np.sin(2*r.y[0,-1])/2/(1-2*al*np.sin(r.y[0,-1])**2))
