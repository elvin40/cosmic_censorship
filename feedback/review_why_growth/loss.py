"""Independent test of law (3.1): the loss computed from delta zeta directly (zeta = -int_0^1 B theta dx/x, B = gbar/gbar(1)), against 1+a-(log q)'.
flux.py computes only the second form, so its mean is 1+kappa-rate by construction. Reads ../domination/data/*.npz."""
import numpy as np, os, sys
D=os.path.dirname(os.path.abspath(__file__))+'/../domination/data/'
for nm in sys.argv[1:]:
    z=np.load(D+nm+'.npz'); h,d,A,x,t,g=(z[k] for k in ('hs','d','A','x','ts','g')); xi=np.r_[0,1/x[1:]]; av=lambda y:y@A.T
    th=h-av(h); ta=d-av(d); G=np.exp(av(th*th*xi)*x); gb=av(G); Q=av(2*th*ta*xi)*x; dl=av(G*Q)/gb
    a=(G/gb-1)[:,-1]; q=(Q-dl)[:,-1]; B=gb/gb[:,-1:]; dB=B*(dl-dl[:,-1:])
    ze=-av(B*th*xi)[:,-1]; dz=-av((B*ta+dB*th)*xi)[:,-1]
    L1=2*ze*dz/q; L2=1+a-np.gradient(np.log(abs(q)*g),t,edge_order=2); k=slice(3,-3); mean=lambda y:np.trapezoid(y,t)/(t[-1]-t[0])
    print('%-9s one sign %s  mean loss: direct %.4f, from law %.4f; median |difference| %.1e, max %.1e; <zeta^2>-kappa %.1e; min|q|/max|q| (per unit sup|tau|) %.3f'%(nm,(q*q[0]>0).all(),mean(L1),mean(L2),np.median(abs(L1-L2)[k]),abs(L1-L2)[k].max(),mean(ze**2)-mean(a),(abs(q)/abs(ta).max(1)).min()/(abs(q)/abs(ta).max(1)).max()),flush=True)
