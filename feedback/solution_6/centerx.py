"""Extrapolation of the central field h_c(T) in the number of the solution. h_c is monotone between its extrema (one per half period), so T is a smooth function of psi, h_c=h_max cos(psi), and T(psi)-H psi/pi has period pi.
T(psi)/H and h_max/H are extrapolated as polynomials in 1/H at fixed psi. Test: python centerx.py  (solution 5 from 2,3,4)"""
from seed import *
M=1200; PS=(np.arange(M)+.5)*np.pi/M
def shape(f):
    c,H=cen(f); K=len(c); w=np.pi*np.arange(1,2*K,2); g=lambda t,m=0:np.real(np.exp(1j*np.outer(t,w))@(c*(1j*w)**m)); t=np.linspace(0,1,20001); v=g(t); i=np.argmax(abs(v)); s=np.sign(v[i]); t0=t[i]
    for _ in range(8): t0-=g([t0],1)[0]/g([t0],2)[0]
    hm=s*g([t0])[0]; tt=np.linspace(0,1,40001); vv=s*g(t0+tt); assert (np.diff(vv)<1e-13).all(),'not monotone'; T=np.interp(-hm*np.cos(PS),-vv,tt)
    for _ in range(20): d=(s*g(t0+T)-hm*np.cos(PS))/(s*g(t0+T,1)); T=T-np.clip(d,-1e-3,1e-3)
    return T,hm/H,H
def predict(fs,H,K):
    S=[shape(f) for f in fs]; w=lag(1/np.array([s[2] for s in S]),np.array([1/H]))[0] if len(S)>1 else [1.]; T=sum(a*s[0] for a,s in zip(w,S)); hm=H*sum(a*s[1] for a,s in zip(w,S)); m=40; Te=np.r_[T[-m:]-1,T,T[:m]+1]; pe=np.r_[PS[-m:]-np.pi,PS,PS[:m]+np.pi]; assert (np.diff(Te)>0).all(),'T not monotone'
    n=8192; u=np.arange(n)/n+T[0]-.5*(T[0]-T[-1]+1); h=hm*np.cos(mis(Te,pe,k=5)(u)); w=np.pi*np.arange(1,2*K,2); return align(2/n*np.exp(-1j*np.outer(w,np.arange(n)/n))@h)
if __name__=='__main__':
    c,H=cen(D0+'/st/s5B'); c=align(c); k=np.arange(1,2*len(c),2)
    for fs in (['s2B','s3B','s4C'],['s3B','s4C'],['s5B']):
        p=predict([D0+'/st/'+f for f in fs],H,len(c)); d=p-c; print(fs,'relative error of h_c %.5f, of its derivative %.5f, coefficients 40, 60, 100: %.1e %.1e %.1e (true %.1e %.1e %.1e)'%(np.linalg.norm(d)/np.linalg.norm(c),np.linalg.norm(d*k)/np.linalg.norm(c*k),*abs(p[[40,60,100]]),*abs(c[[40,60,100]])))
