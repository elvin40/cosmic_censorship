"""Is the growth of the time-averaged full operator a frame effect? New coordinate x=y/(1+c(t)(1-y)), c=A cos(2 pi t/H+ph); chi(t,y)=psi(t,x(y)); average the transformed generator. usage frame.py NAME STEPS [ne k]"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../no_mode']; import lib
nm,m=sys.argv[1],int(sys.argv[2]); d=lib.load(nm,m,tuple(map(int,sys.argv[3:5]))); s,H,ts,L=d['s'],d['H'],d['ts'],d['L']; x=s.x; ev=s.ev if hasattr(s,'ev') else s.o.ev; DX=s.D if hasattr(s,'D') else s.o.D
for A in (0.,.2,.4):
    for ph in ((0.,) if A==0 else (0.,np.pi/2,np.pi,3*np.pi/2)):
        Y=np.zeros_like(L[0])
        for i,t in enumerate(ts):
            c,cd=A*np.cos(2*np.pi*t/H+ph),-A*2*np.pi/H*np.sin(2*np.pi*t/H+ph); X=x/(1+c*(1-x)); T=ev(np.clip(X,0,1)); Ti=ev(np.clip(x*(1+c)/(1+c*x),0,1)); xd=-x*(1-x)*cd/(1+c*(1-x))**2
            Y+=(.5 if i in(0,m) else 1.)/m*(T@L[i]+xd[:,None]*(T@DX))@Ti
        z=np.linalg.eigvals((Y-Y[0])[1:,1:]); z=z[np.argsort(-z.real)]; print(nm,'A %.1f phase %.2f'%(A,ph),np.round(z[:4],3),flush=True)
