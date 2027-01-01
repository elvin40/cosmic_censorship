"""From the stored segments of j3.py: (1) conversion of the exit cone (axis h_x, weight w_x, 0.8) into the first moving cone; (2) hypothesis (iii) of Theorem 5: smallest growth of l_0 on the first cone with constant 0.4; (3) the rest as ONE map against step by step; (4) scalar content: cos2 of the axis of the first cone with the leading left vector and of the leading mode with the axis. usage: extra.py NAME N"""
from j3 import *
nm,N=sys.argv[1],int(sys.argv[2]); b=load(nm,N); S=segs(b,nm,N); K=len(S); t=b.tf+.75-b.H+np.arange(K+1)*b.H/K; F=[b.bg(x/b.H) for x in t]; Q=[b.C[-1]*f['xs'] for f in F]; fx=F[K]; Fx=Fr(b,fx,W(fx,2)); B=Fx.r*Fx.ax(fx['hx']); BK=B; v=F[0]['hx']; ke=int(np.argmin(abs(t-b.tf+2)))
for k in range(K-1,-1,-1):
    B=S[k].T@B; B/=np.linalg.norm(B)
    if k==ke: Be=B
for k in range(ke): v=S[k]@v; v/=abs(v).max()
w0=w2(F[0],Q[0],B,F[0]['hx']); we=w2(F[ke],Q[ke],Be,v)
class G_(Fr):
    def __init__(s,f,q,w): s.r=np.sqrt(np.maximum(q*w,0)); s.i=s.r>1e-13*s.r.max(); s.e=un(s.r*f['Vx'])
    def fn(s,B): return un(s.pr(np.where(s.i,B/np.maximum(s.r,1e-300),0)))
f0,fe=G_(F[0],Q[0],w0),G_(F[ke],Q[ke],we); u0,ue=f0.fn(B),fe.fn(Be); F0x=Fr(b,F[0],W(F[0],2)); cv=maxexit(red(np.eye(N),F0x,f0),F0x.ax(F[0]['hx']),u0,.8,F0x)
L=np.eye(N)
for k in range(ke): L=S[k]@L
P=np.eye(N)
for k in range(ke,K): P=S[k]@P
T=red(P@L,f0,f0); y=T.T@u0; a=y@u0; c=np.linalg.norm(y-a*u0); y*=np.sign(a); rt=np.log(max(abs(a)-c*np.sqrt(1/.4-1),1e-300))/b.H
one=maxexit(red(L,f0,fe),u0,ue,.4,f0); e,U=np.linalg.eig(T); i=np.argmax(abs(e)); m=un(U[:,i].real); e2,V=np.linalg.eig(T.T); l=un(V[:,np.argmax(abs(e2))].real)
print('%s N %d H %.3f | exit cone 0.80 -> %.3f in the first cone | growth of l_0 on the first cone: exponent >= %.3f (rate of the mode %.3f) | rest as one map: 0.40 -> %.3f | cos2(axis of first cone, leading left vector) %.6f, cos2(axis, mode) %.3f'%(nm,N,b.H,cv,rt,np.log(abs(e[i]))/b.H,one,(u0@l)**2,(u0@m)**2),flush=True)
