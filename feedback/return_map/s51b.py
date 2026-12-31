"""Second background grid for the drift solution (5,1): Newton of stable_naked/second.py from the interpolated 81-point solution. args nt ne k"""
import os,sys; D=os.path.dirname(os.path.abspath(__file__)); R_=D; nt,ne,k=map(int,sys.argv[1:4]); sys.dont_write_bytecode=True
from modes import background; s0,H_,_,c_,hf_=background('s51','a'); os.chdir(D+'/../stable_naked'); sys.path.insert(0,'.'); from second import *
import resource; nt,ne,k=map(int,sys.argv[1:4])
f=make_interp_spline(np.r_[s0.sg-1,s0.sg,s0.sg+1],np.r_[s0.W,s0.W,s0.W],k=5); sg=np.arange(nt)/nt; W=f(sg); W/=W.mean()
s=S(nt,ne,k,.04,W=W,X1=1.04); k_=np.fft.fftfreq(nt,1/nt); s.D1=np.real(np.fft.ifft(2j*np.pi*k_[:,None]*np.fft.fft(np.eye(nt),axis=0),axis=0))/W[:,None]
tt=s.t(H_); h=hf_(tt)@s0.ev(np.minimum(s.x,1.04)).T-c_/H_*tt[:,None]; h,P,kp,st=newton(s,h,H_,c_/H_); a,am,fl,mu=cone(s,h,P,kp); print('P %.6f kap %.6f <a> %.6f flux id %.1e nx %d rss %d'%(P,kp,am,fl,s.nx,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)); assert st<1e-6; np.savez(R_+'/s51_b.npz',h=h,P=P,kap=kp,W=s.W,x=s.x,ne=ne,k=k)
