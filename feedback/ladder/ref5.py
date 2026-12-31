"""interpolate to another grid, then homotopy. ref5.py in out nt ne k eps"""
import sys; from hom import *
s0,h0,H0=load(sys.argv[1]+'.npz'); nt,ne,k=map(int,sys.argv[3:6]); f=np.fft.fft(s0.W); g=np.zeros(nt,complex); g[:40]=f[:40]; g[-39:]=f[-39:]; s=S(nt,ne,k,float(sys.argv[6]),W=np.real(np.fft.ifft(g))*nt/s0.nt,X1=s0.X1); h=interp(s0,h0,H0,s); q=s.cone(h,H0); print('start P1a',q['P1a'],'tails',s.tails(h),flush=True)
h,H,ok=homotopy(s,h,H0,out=sys.argv[2]); save(sys.argv[2],s,h,H); q=s.cone(h,H); print(sys.argv[2],ok,'P %.8f <a> %.9f P(1-a) %.9f flux %.1e tails %.1e %.1e 1-amax %.3e'%((2*H,q['am'],q['P1a'],q['flux'])+s.tails(h)+(1-q['a'].max(),)),flush=True)
