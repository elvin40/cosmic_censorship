"""Second formulation: global collocation in (t=-log r_C, x=r/r_C) with the operators of ../ladder/full.py; C (x=1) is an interior grid point.
h=kap*t+h~, h~ periodic with P. Spectral in t (warped), dense Newton. Unknowns h~, P, kap; side conditions: time phase, constant of phi. Then growing modes (perturbation e^{zt}d, d periodic).
args: ref-file nt ne k out [modes]"""
import os,sys,json,time
import numpy as np
sys.path.insert(1,'../ladder'); sys.path.insert(1,'../rising'); from full import S
from gen import *; from scipy.interpolate import make_interp_spline; import scipy.linalg as sl
def sample(u,nt,ne,k,eps=.04,X1=1.04,al=.5,ndn=192):
    K_=(len(u)-2)//2; d=G(K_,ndn,False,cfl=.4,w0=.002,oC=16); P=np.exp(u[-1]); kp=u[-2]; w1,w2=d.lines(u); L=d.march(u[:,None],[w2],keep=True); q=d.cone(L[-1][1][...,0],P,kp); n=ndn
    lx=np.log(q['XC'])/P; e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,d.k))@np.fft.fft(f,axis=0)/n); sg=np.arange(nt)/nt; T=sg.copy()
    for _ in range(300): T=T+.3*(sg-(T-(1-al)*e2(lx,T)))
    W=1-al*np.real(np.fft.ifft(2j*np.pi*np.fft.fftfreq(nt,1/nt)*np.fft.fft(e2(lx,T)))); XC=e2(q['XC'],T); X=np.array([e2(l[1][0,:,0],T) for l in L])/XC; sh=kp*P*e2(lx,T); h=np.array([e2(l[1][1,:,0],T) for l in L])+sh; h0=e2(d.Od@u[:-2],T)+sh; hC=np.array([e2(z,T) for z in q['h']])+0; hC[0]+=sh
    s=S(nt,ne,k,eps,W=W,X1=X1); o=np.zeros((nt,s.nx)); f=s.x<.96
    for i in range(nt): x=np.r_[0,X[:,i]]; y=np.r_[h0[i],h[:,i]]; j=x<.985; o[i,f]=make_interp_spline(x[j],y[j],k=7)(s.x[f]); yy=1-s.x[~f]; o[i,~f]=sum(hC[m][i]*yy**m for m in range(len(hC)))
    k_=np.fft.fftfreq(nt,1/nt); assert nt%2; s.D1=np.real(np.fft.ifft(2j*np.pi*k_[:,None]*np.fft.fft(np.eye(nt),axis=0),axis=0))/W[:,None]
    return s,o,P,kp
def newton(s,h,P,kp,it=12):
    nt,nx=h.shape; n=nt*nx
    for i in range(it):
        f,J=s.rhs(h,True); ht=s.D1@h; R=ht/P+kp-f; M=np.zeros((n+2,n+2)); M[:n,:n]=np.kron(s.D1/P,np.eye(nx))
        for a in range(nt): q=slice(a*nx,(a+1)*nx); M[q,q]-=J[a]
        M[:n,n]=-(ht/P**2).ravel(); M[:n,n+1]=1; M[n,:n]=ht.ravel()/np.linalg.norm(ht); M[n+1,:n]=1/np.sqrt(n); d=sl.solve(M,-np.r_[R.ravel(),0,0],overwrite_a=True,check_finite=False); st=np.sqrt((d[:n]**2).mean())
        print('  it %d residual %.2e step %.2e P %.9f kap %.9f'%(i,np.sqrt((R**2).mean()),st,P,kp),flush=True)
        a=min(1,.5/max(abs(d[:n]).max(),1e-99)); h=h+a*d[:n].reshape(h.shape); P+=a*d[n]; kp+=a*d[n+1]
        if st<1e-9 or not np.isfinite(st): break
    return h,P,kp,st
def cone(s,h,P,kp): th,G_,B=s.fields(h); a=G_@s.eC-1; F=s.D1@(h@s.AC)/P+kp; fl=s.D1@(1/(1+a))/P-((1+F**2)/(1+a)-1); return a,(a*s.W).mean(),abs(fl).max(),(1-B/G_)
if __name__=='__main__':
    f,nt,ne,k,out=sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5]; u=np.array(json.load(open(f))[-1]['u']); t=time.time(); s,h,P,kp=sample(u,nt,ne,k); h,P,kp,st=newton(s,h,P,kp); a,am,fl,mu=cone(s,h,P,kp)
    print(out,nt,s.nx,'P %.9f <a> %.9f kap %.9f mass-flux identity %.1e tails %.1e %.1e max mu inside %.5f a in [%.5f,%.5f] %.0fs'%(P,am,kp,fl,*s.tails(h),mu[:,s.x<=1].max(),a.min(),a.max(),time.time()-t),flush=True); np.savez('sol/%s.npz'%out,h=h,P=P,kap=kp,W=s.W,x=s.x)
    if len(sys.argv)>6:
        n=h.size; J=s.rhs(h,True)[1]; M=-np.kron(s.D1/P,np.eye(s.nx))
        for i in range(nt): q=slice(i*s.nx,(i+1)*s.nx); M[q,q]+=J[i]
        w,V=sl.eig(M,overwrite_a=True,check_finite=False); j=np.where((w.real>.02)&(abs(w.imag)<=np.pi/P*1.0001))[0]; j=j[np.argsort(-w[j].real)]; F=np.abs(np.fft.fft(V[:,j].reshape(nt,s.nx,-1),axis=0)).sum(1); hf=F[nt//3:nt-nt//3].sum(0)/F.sum(0)
        print('modes (time shift = %.5f):'%(1-am),['%.5f%+.5fi hf %.0e'%(z.real,z.imag,q) for z,q in zip(w[j],hf)],'%.0fs'%(time.time()-t),flush=True)
