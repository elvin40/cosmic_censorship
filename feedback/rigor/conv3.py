"""grid data of solutions 1 and 3 in the format of second_grid.npz"""
import sys,os,numpy as np
sys.dont_write_bytecode=True; os.chdir(sys.argv[1]); sys.path.insert(0,os.getcwd())
from load import *; import twom
s,u=twom.loadm(sys.argv[2]); n=161; x=(1-np.cos(np.pi*np.arange(n)/(n-1)))/2; H=u[-1]
A,N,F,_=s.split(u); print('2H',2*H,s.nt,'t map',s.ts[:3])
Y=sample(s,u,x); h,ph,G,B=Y; t=s.ts*H     # rows at the times s.ts (not uniform); resample to a uniform t grid by solving the Fourier interpolation
k=np.fft.fftfreq(s.nt,1/s.nt); sig=np.arange(s.nt)/s.nt; tt=np.arange(s.nt)/s.nt; j=np.arange(len(s.mp)); w=np.where(j==0,1.,2.); m=lambda q:np.real(np.exp(2j*np.pi*np.outer(q,j))@(w*s.mp)); q=tt.copy()
for _ in range(20000): q=q-.3*(q-m(q)-tt)
print('inverse map error',abs(q-m(q)-tt).max()); E=np.exp(2j*np.pi*np.outer(q,k)); O=np.exp(1j*np.pi*np.outer(q,2*k+1)); fe=lambda f:np.real(E@np.fft.fft(f,axis=0))/s.nt; fo=lambda f:np.real(O@np.fft.fft(f*np.exp(-1j*np.pi*sig)[:,None],axis=0))/s.nt
np.savez(sys.argv[3],h=fo(h),phi=fo(ph),G=fe(G),B=fe(B),x=x,t=tt*H,half_period=H)
