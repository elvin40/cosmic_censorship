"""Second order in time, fast evaluation of max_s lambda_min F0 by the eigenvalue count of a rank-two change of a diagonal matrix; compared with the dense evaluation of instant.py on random (slice, gamma). Largest delta with a periodic solution, by bisection.
usage: instant3.py NAME N nt lo hi 'a0 a1 g be' ['a0 a1 g be' ...]"""
import sys; A=sys.argv; Ws=A[6:]; lo0,hi0=float(A[4]),float(A[5]); nm,N,nt=A[1],int(A[2]),int(A[3])
import numpy as np
import ctypes,os; _l=ctypes.CDLL(os.path.dirname(os.path.abspath(__file__))+'/low.so').low; _l.restype=ctypes.c_double; _p=np.ctypeslib.ndpointer(dtype=float,flags='C'); _l.argtypes=[ctypes.c_int,_p,_p,_p,ctypes.c_double,ctypes.c_double]
def low(P,g,s): return np.array([_l(len(P[0]),*P,g,float(z)) for z in s])      # low.c: cc -O3 -ffast-math -shared -o low.so low.c
def Mf(P,y,s0):
    g=np.exp(y); w=3.; 
    for k in range(9):
        S=s0+np.linspace(-w,w,9); v=low(P,g,S); i=int(v.argmax()); s0=S[i]
        if 0<i<8: w=w/4*1.2
        if w<4e-3: break
    return v[i]/g,s0
import instant_pieces as ip
for W in Ws:
    q=tuple(float(v) for v in W.split()); T=ip.slices(nm,N,nt,q); dt=T[0][-1]; T2=[]
    for (Am,u,c,_) in T: L,U=np.linalg.eigh(Am); T2.append(tuple(np.ascontiguousarray(z) for z in (L,U.T@u,U.T@c)))
    rg=np.random.default_rng(0); err=0
    for _ in range(40):
        i=rg.integers(nt); y=rg.uniform(-3,-.3); s=rg.uniform(0,5); err=max(err,abs(low(T2[i],np.exp(y),[s])[0]-np.linalg.eigvalsh(ip.F0(T[i],np.exp(y),s))[0]))
    def closes(d):
        y=-.3; s=2.; old=None
        for per in range(24):
            Y=[];Sv=[]
            for i in range(nt):
                P0,P1=T2[i],T2[(i+1)%nt]; t=0.; Y.append(y)
                def R(t,y,s): a,s1=Mf(P0,y,s); b,s2=Mf(P1,y,s1); return (1-t)*a+t*b-d,(1-t)*s1+t*s2
                while t<1-1e-9:
                    v,s=R(t,y,s); h=min(1-t,.1/max(abs(v),1e-9)/dt); v2,_=R(t+h/2,min(y+h*dt*v/2,-1e-3),s); y=min(y+h*dt*v2,-1e-3); t+=h
                    if y<-8: return False,per+1,Y,Sv
                Sv.append(s)
            if old is not None and abs(y-old)<5e-4: return True,per+1,Y,Sv
            old=y
        return None,per+1,Y,Sv
    lo,hi=lo0,hi0; best=None
    for it in range(7):
        d=(lo+hi)/2; r=closes(d)
        if r[0]: lo=d; best=(d,r)
        else: hi=d
    print(nm,'N',N,'nt',nt,q,'fast against dense %.0e'%err,'| largest delta in (%.4f,%.4f)'%(lo,hi),'' if best is None else 'at the lower value c2 in [%.3f,%.3f], mean s %.3f'%(np.exp(min(best[1][2])),np.exp(max(best[1][2])),np.mean(best[1][3])),flush=True)
