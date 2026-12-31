"""second coordinate system for solution n: lines from the modified reference metric B0 = 1 + c (B-1), 0<c<1. args: n c. writes data/lines<n>.npz; near.py uses it as solution n+100.
Better resolved than the original lines at the center and at C (Chebyshev tails)."""
from near import *
n,c=int(sys.argv[1]),float(sys.argv[2]); b=background(n,200); H=b['H']; nt=len(b['W']); m=768; k=np.fft.fftfreq(nt,1/nt); t=np.arange(2*m+1)/(2*m); E=np.exp(2j*np.pi*np.outer(t,k)); up=lambda a:np.real(E@(np.fft.fft(a,axis=0)/nt))
Xb=np.c_[0*t,up(b['x'])[:,::-1]]; B=up(b['B'])[:,::-1]; B=np.c_[B[:,0],B]; W=up(b['W']); ns,nk=64,40
bf=lambda i,x:1+c*(np.interp(x,Xb[i],B[i])-1); cc=np.cos(np.pi*np.arange(ns)[::-1]/(ns-1)); sg=(1+cc)/2; X=1-sg; dt=H/m; T=[]; f=lambda i,X:W[i]*(X-(1-sg)*bf(i,X))
for r in range(25):
    for i in range(m,0,-1):
        k1=f(2*i,X);k2=f(2*i-1,X-dt/2*k1);k3=f(2*i-1,X-dt/2*k2);k4=f(2*i-2,X-dt*k3); X=X-dt/6*(k1+2*k2+2*k3+k4); X[0]=1.; X[-1]=0.
        if r==24: T.append(X.copy())
T=np.array(T[::-1]); C=np.fft.fft(T,axis=0)[:nk]/m; V=np.cos(np.outer(np.arccos(cc),np.arange(ns))); ln=(np.linalg.inv(V)@C.T).T; np.savez(HERE+'/data/lines%d.npz'%n,ln=ln); print('n',n,'c',c,'tails',abs(ln)[-3:].max(),abs(ln)[:,-3:].max(),'min x step',(-np.diff(T,axis=1)).min())
