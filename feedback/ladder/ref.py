"""refine a solution: ref.py in out nt ne k eps"""
import sys,time; from full import *
s0,h0,H0=load(sys.argv[1]+'.npz'); nt,ne,k=map(int,sys.argv[3:6]); eps=float(sys.argv[6])
f=np.fft.fft(s0.W); n0=s0.nt; g=np.zeros(nt,complex); m=min(n0,nt)//2-1; m=min(m,40); g[:m]=f[:m]; g[-m+1:]=f[-m+1:]; W=np.real(np.fft.ifft(g))*nt/n0
s=S(nt,ne,k,eps,W=W,X1=s0.X1); h=interp(s0,h0,H0,s); t=time.time(); h,H,ok=s.newton(h,H0); q=s.cone(h,H); print(sys.argv[2],ok,'P %.10f <a> %.10f P(1-a) %.10f flux %.1e tails %.1e %.1e amax %.8f mumax %.6f  %.0fs'%((2*H,q['am'],q['P1a'],q['flux'])+s.tails(h)+(q['a'].max(),q['mu'][:,s.x<=1].max(),time.time()-t)),flush=True); save(sys.argv[2],s,h,H)
