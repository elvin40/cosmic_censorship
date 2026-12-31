"""Normal-field spectrum of echoing solution 2 (ladder/s2a.npz), uniform time grid.  fe2.py NT NE K EPS ks"""
import sys; A=sys.argv[:]
import numpy as np, os
src=open('fe.py').read().split("h,x,P,ev=load('1')")[0]; sys.argv=[A[0]]+A[1:4]+[A[5],'0']; exec(src)
import full; D=D0+'/../ladder/'; s0,h0,H0=full.load(D+A[6]); s=S(nt,ne,K,float(A[4]),X1=1.05); h=full.interp(s0,h0,H0,s); h1,H,ok=s.newton(h,H0,verb=False,tol=1e-8); print(A[6],'FE nx',s.nx,'nt',nt,'converged',ok,'P %.7f'%(2*H),flush=True)
exec("cc=np.fft"+open('fe.py').read().split("\ncc=np.fft")[1])
