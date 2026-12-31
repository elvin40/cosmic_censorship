"""Sign of the shift response Q and range of theta^2-zeta^2 for further solutions (background on C only): ladder s4, index (6,1)."""
from modes import *; import full,glob
def rep(nm,s,h,H,dph,t):
    a,th,ph=cone(s,h); ze=-dph(ph); f=th**2-ze**2; n=len(t); tt=np.r_[t,t[0]+H]; e=lambda y:np.r_[y,y[0]]; tr=lambda y:np.r_[0,np.cumsum((y[1:]+y[:-1])/2*np.diff(tt))]; b=tr(e(1-a)); I=tr(np.exp(b)*e((1+a)*f)); Q=(I+I[-1]/(np.exp(b[-1])-1))/np.exp(b)
    print(nm,'H %.4f kappa %.4f theta^2-zeta^2 in [%.3f,%.3f] Q in [%.3f,%.3f]'%(H,1-b[-1]/H,f.min(),f.max(),Q.min(),Q.max()),flush=True)
for f in ('s2r','s3a','s4r','s4a','s5t'):
    p=D+'/../ladder/%s.npz'%f
    if os.path.exists(p): s,h,H=full.load(p); rep(f,s,h,H,lambda p_:(s.Dt@p_)/H,s.t(H))
for f in ('s51_81','s61_81','s61_113'):
    z=np.load(D+'/../index/sol/last_%s.npz'%f); s=full.S(len(z['h']),int(z['ne']),int(z['k']),.04,W=z['W'],X1=1.04)
    if abs(s.x-z['x']).max()>1e-12: print(f,'grid mismatch'); continue
    H=float(z['P']); kp=float(z['kap']); nt=len(z['h']); k_=np.fft.fftfreq(nt,1/nt); D1=np.real(np.fft.ifft(2j*np.pi*k_[:,None]*np.fft.fft(np.eye(nt),axis=0),axis=0))/z['W'][:,None]; rep(f,s,z['h'],H,lambda p_:D1@p_/H+kp,s.t(H))
