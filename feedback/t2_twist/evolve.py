"""Evolve T^2-symmetric vacuum with twist toward R=0. tau=-ln R, R(0)=1. Fields on a periodic grid.
usage: evolve.py CASE N TAUMAX ; result in CASE_N.npz (skip if present)."""
import sys,os,json
import numpy as np
case,N,TM=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); out=f'{case}_{N}.npz'
if os.path.exists(out): sys.exit('exists '+out)
# a: U amplitude, c0+c1 cos: z_P, A=b cos, A_R ~ d cos, K
C=dict(pol_weak=(.3,.8,1.2,0,0,.1),pol_strong=(.3,.8,1.2,0,0,1.),pol_pos=(.3,1.,.5,0,0,.3),
       gen_weak=(.3,.8,1.2,.5,.3,.1),gen_strong=(.3,.8,1.2,.5,.3,1.),gowdy=(.3,.8,1.2,.5,.3,0.),
       flat_plateau=(0.,2.,0.,0,0,.3), near_flat=(.05,2.,.1,.05,.05,.3))[case]
a,c0,c1,b,d,K=C
x=2*np.pi*np.arange(N)/N; h=2*np.pi/N
def dx(f): return (8*(np.roll(f,-1,-1)-np.roll(f,1,-1))-(np.roll(f,-2,-1)-np.roll(f,2,-1)))/(12*h)
def ko(f): return (np.roll(f,-3,-1)+np.roll(f,3,-1)-6*(np.roll(f,-2,-1)+np.roll(f,2,-1))+15*(np.roll(f,-1,-1)+np.roll(f,1,-1))-20*f)/64
U=a*np.cos(x); A=b*np.cos(x); zP=c0+c1*np.cos(x); zQ=np.exp(2*U)*d*np.cos(x); la=np.zeros(N)
# constraint (ln w)_theta = 2U_theta z_P + e^{2U} A_theta z_Q (R=1, alpha=1), spectral integration
def Dsp(f): return np.fft.irfft(1j*np.arange(N//2+1)*np.fft.rfft(f),N)
rhs0=2*Dsp(U)*zP+np.exp(2*U)*Dsp(A)*zQ; k=np.arange(N//2+1); F=np.fft.rfft(rhs0); assert abs(F[0])/N<1e-12
F[1:]/=1j*k[1:]; lw=np.fft.irfft(F,N); lw+=(2*np.log(K) if K>0 else -np.inf)-0
y=np.array([U,A,zP,zQ,la,np.where(np.isfinite(lw),lw,-1e9),np.zeros(N),np.zeros(N)])  # + int P, int |g|
def aux(y,R):
    U,A,zP,zQ,la,lw=y[:6]; sa=np.exp(la/2); return zP,zQ,2*R*sa*dx(U),sa*np.exp(2*U)*dx(A),np.exp(np.maximum(lw,-700))*(K>0),R*sa
def loss(zP,zQ,JP,JQ,w):  # kappa - lambda_max on areal slices
    kt=((zP-1)**2+zQ**2+JP**2+JQ**2-1+w)/4; n=len(zP); M=np.zeros((n,3,3))
    M[:,0,0]=kt; M[:,1,1]=zP/2; M[:,2,2]=1-zP/2; M[:,1,2]=M[:,2,1]=zQ/2; M[:,0,2]=M[:,2,0]=np.sqrt(w)/2
    return kt+1-np.linalg.eigvalsh(M)[:,-1]
def f(t,y):
    R=np.exp(-t); zP,zQ,JP,JQ,w,s=aux(y,R); xP=zP-1
    return np.array([-zP/2,-R*np.exp(-2*y[0])*zQ,-s*dx(JP)+w/2*zP-zQ**2+JQ**2,-s*dx(JQ)+w/2*zQ+xP*zQ-JP*JQ,w,
        2-(zP**2+zQ**2+JP**2+JQ**2)/2+w/2,loss(zP,zQ,JP,JQ,w),abs(s*dx(y[4]))])
def diag(t,y):
    R=np.exp(-t); zP,zQ,JP,JQ,w,s=aux(y,R); m=np.exp(-y[4]/2)*h; e=zP**2+zQ**2+JP**2+JQ**2
    H=((e+w+4)*m).sum(); KK=((e-2*zP+w+4)*m).sum(); con=(np.abs(s*dx(y[5])-(zP*JP+zQ*JQ)).max() if K>0 else 0)
    return [t,H,KK,(2*(zQ**2+JP**2)*m).sum(),(2*(JP**2+JQ**2)*m).sum(),con,w.max(),y[4].max(),y[4].min(),y[6].min(),y[7].max()]
t=0.; log=[diag(t,y)]; snaps=[]; nxt=1.; step=0
while t<TM-1e-12:
    _,_,JP,JQ,w,s=aux(y,np.exp(-t)); e=y[2]**2+y[3]**2+JP**2+JQ**2
    dt=min(.35*h/s.max(),.05/(1+.25*e.max()+w.max()),nxt-t)
    k1=f(t,y);k2=f(t+dt/2,y+dt/2*k1);k3=f(t+dt/2,y+dt/2*k2);k4=f(t+dt,y+dt*k3); y=y+dt/6*(k1+2*k2+2*k3+k4)
    y[:4]+=.02*ko(y[:4]); t+=dt; step+=1
    if step%20==0: log.append(diag(t,y))
    if abs(t-nxt)<1e-12: snaps.append(y.copy()); nxt+=1
    if not np.isfinite(y).all() or step>400000: print('STOP',t,step); break
log=np.array(log); np.savez_compressed(out,log=log,snaps=np.array(snaps)[:, :, ::max(1,N//1024)],x=x[::max(1,N//1024)])
T=log[:,0]; q=lambda f:np.sum((f[1:]+f[:-1])/2*np.diff(T))
print(case,N,'t',round(t,2),'steps',step)
print(' H0,Hend, H-balance defect',log[0,1],log[-1,1],log[0,1]-log[-1,1]-q(log[:,3]),' K0,Kend,defect',log[0,2],log[-1,2],log[0,2]-log[-1,2]-q(log[:,4]),'max constraint defect',log[:,5].max())
for i,S in enumerate(snaps):
    R=np.exp(-(i+1)); zP,zQ,JP,JQ,w,s=aux(S,R); J=np.sqrt(JP**2+JQ**2)
    print(f' tau={i+1} |zP|<1.9:{np.mean(abs(zP)<1.9):.3f} |zP-2|<.1:{np.mean(abs(zP-2)<.1):.3f} med zP:{np.median(zP):.2f} med|zQ|:{np.median(abs(zQ)):.1e} med J:{np.median(J):.1e} med w:{np.median(w):.1e} max w:{w.max():.1e} maxlnalpha:{S[4].max():.2f} med:{np.median(S[4]):.2f} intP min/med:{S[6].min():.3f}/{np.median(S[6]):.3f} max int|g|:{S[7].max():.2f}')
