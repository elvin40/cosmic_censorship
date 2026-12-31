"""Sample the echoing solutions on (t,x), 0<=x<=1. args: n (1,2,3). Writes out/sol<n>.npz: t/H grid, x grid, G,B,h,ph, H. Fields from second/ and third/ (read only)."""
import sys,os,numpy as np
n=int(sys.argv[1]);D=os.path.dirname(os.path.abspath(__file__));P=D+('/../third' if n==3 else '/../second');os.chdir(P);sys.path.insert(0,P)
if n==3:
    from twom import loadm;from load import sample;s,u=loadm('sol/third_K32.npz');ts=s.ts
else:
    from load import load,sample;s,u=load('sol/'+{1:'thr_two',2:'second_K64'}[n]+'.npz');ts=s.tau
x=np.r_[0,np.sort((1-np.cos(np.pi*(np.arange(160)+.5)/160))/2),1];o=sample(s,u,x)
np.savez(D+'/out/sol%d.npz'%n,ts=ts,x=x,f=o,H=u[-1]);print(n,'H',u[-1],'nt',s.nt,'mean a',s.info(u).get('a'))
