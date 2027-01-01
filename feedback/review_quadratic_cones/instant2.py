"""As instant.py, but second order in time for log gamma (midpoint rule; M linear in time between the slices). Bisection for the largest delta with a periodic solution. usage: instant2.py NAME N nt a0 a1 g be lo hi"""
import sys; A=sys.argv; lo,hi=float(A[8]),float(A[9]); sys.argv=A[:8]
from instant import *
def Mv(P,y,s0):
    g=np.exp(y); f=lambda s:-np.linalg.eigvalsh(F0(P,g,s))[0]; o=minimize_scalar(f,bounds=(s0-3,s0+3),method='bounded',options=dict(xatol=3e-3))
    if abs(o.x-s0)>2.9: o=minimize_scalar(f,bounds=(-25,25),method='bounded',options=dict(xatol=3e-3))
    return -o.fun/g,o.x
def closes(d):
    y=-.3; s=2.; old=None
    for per in range(16):
        Y=[];S=[]
        for i in range(nt):
            P0,P1=T[i],T[(i+1)%nt]; t=0.; Y.append(y)
            def R(t,y,s): a,s1=Mv(P0,y,s); b_,s2=Mv(P1,y,s1); return (1-t)*a+t*b_-d,(1-t)*s1+t*s2
            while t<1-1e-9:
                v,s=R(t,y,s); h=min(1-t,.15/max(abs(v),1e-9)/dt); v2,s2=R(t+h/2,min(y+h*dt*v/2,-1e-3),s); y=min(y+h*dt*v2,-1e-3); t+=h
                if y<-8: return False,per+1,Y,S
            S.append(s)
        if old is not None and abs(y-old)<1e-3: return True,per+1,Y,S
        old=y
    return None,per+1,Y,S
for it in range(7):
    d=(lo+hi)/2; ok,per,Y,S=closes(d); print('  2nd order: delta %+.4f closes %s after %d half periods, c2 in [%.3f,%.3f], mean s %.3f'%(d,ok,per,np.exp(min(Y)),np.exp(max(Y)),np.mean(S) if S else np.nan),flush=True); lo,hi=(d,hi) if ok else (lo,d)
