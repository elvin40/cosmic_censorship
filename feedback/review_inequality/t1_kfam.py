"""k-family with the independent solver and kss.py: rate, stationarity, compact perturbation with delta phi = const near the cone; small-k limit of the correction."""
import sys; B='<repo>/'; sys.path[:0]=[B+'k_selfsimilar',B+'feedback/inequality']
import numpy as np, kss, t_kfam, sim
from scipy.optimize import brentq
from lag import *
print('A. rate from kss.py: k2, lam/2k2, (lam/2k2-1)/k2')
for k2 in (3e-3,1e-2,3e-2):
    b=kss.Background(k2,tm=min(.1,.8*k2+.004),N=14); lam=brentq(lambda s:kss.D(b,np.array([s-1]))[0].real,1.8*k2,2.3*k2,xtol=1e-13); print('  %.4g %.7f %.3f  match %.1e'%(k2,lam/2/k2,(lam/2/k2-1)/k2,b.match_res),flush=True)
print('B. independent solver')
for k2 in (.02,.05,.1,.3):
    G=sim.Grid(min(14/k2+20,650),.05); h,b=t_kfam.bg(k2,G); xi=G.xi[1:]; h=h[1:]; k=k2**.5
    lam=brentq(lambda s:kss.D(b,np.array([s-1]))[0].real,1.5*k2,2.6*k2,xtol=1e-11)
    x=-np.expm1(-xi); T=1.8/k2; E0=geo(xi,h)["E"]; al=tune(xi,h,T,.95,1.05,target=E0); h=al*h
    b1=np.exp(-((xi-2)/.7)**2)                           # dw bump
    c0=.35/k2; b2=np.exp(-((xi-c0)/(c0/4))**2); wd=b1*1.-b2*np.trapezoid(x*b1,xi)/np.trapezoid(x*b2,xi)      # int x dw dxi = 0: delta theta = 0 at the cone
    for n,w in (('dw bump near center',b1),('zero-mean, d phi = const at cone',wd)):
        eta=np.concatenate([[0],np.cumsum(.5*(w[1:]+w[:-1])*np.diff(xi))])
        o,_,_=run(xi,h+1j*EPS*eta,T); t=o[:,0].real; i=np.searchsorted(t,.6*T); r=lambda c:np.log(abs(o[-1,c].imag/o[i,c].imag))/(t[-1]-t[i])
        print('  tuned amplitude-1 = %.1e'%(al-1)); print('  k2=%.2f %-34s rate/2k2: dA %.4f, dE %.4f; kss %.4f; <a>/k2 %.5f, E: %.4f -> %.4f; amplification of dE %.1f'%(k2,n,r(1)/2/k2,r(3)/2/k2,lam/2/k2,o[-1,1].real/T/k2,o[0,3].real,o[-1,3].real,abs(o[-1,3].imag/o[1,3].imag)),flush=True)
