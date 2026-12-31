"""(1) residuals on an independent grid, (2) difference from the evolution data over a shift of the origin of t, (3) growing modes"""
from load import *; import dss
f=sys.argv[1]; s,u=load(f); H=u[-1]
for nx in (64,96,128,176,224): p,v,R,con=check(s,u,nx); i=dss.info(p,v); print('nx',nx,'evolution equation rms %.1e max %.1e'%(np.sqrt(np.mean(R**2)),abs(R).max()),'mass flux rms %.1e max %.1e'%(np.sqrt(np.mean(con**2)),abs(con).max()),'a %.8f mu %.6f tail_x %.1e'%(i['a'],i['mu'],i['tail_x']),flush=True)
if 'second' in f:
    h,x,_,_=load_lead(); m=x<=1; S=sample(s,u,x[m])[0]; F=np.r_[S,-S]; n=len(F); c=np.fft.fft(F,axis=0)/n; k=np.fft.fftfreq(n,1/n)
    B=min((np.sqrt(np.mean((np.real(np.exp(1j*np.pi*np.outer(np.arange(64)/64+q,k))@c)-h[:,m])**2)),q) for q in np.linspace(-.03,.03,121)); print('rms difference from the evolution data %.5f at shift %.4f of half a period; rms of h %.4f'%(*B,np.sqrt(np.mean(h[:,m]**2))),flush=True)
