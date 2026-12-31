"""initial data for full.py from a dn.py central field (third/sol). usage: start.py file out nt nx c"""
import sys,os; T='<repo>/feedback/third/'; sys.path.insert(1,T); sys.dont_write_bytecode=True
import numpy as np; from dn import DN; from full import S; from scipy.interpolate import make_interp_spline
def sample(c,H,nt,ne,k,eps,al=.5,X1=1.08,ndn=192):
    K=len(c)//2; d=DN(K,ndn,ymatch=.25,oC=10,w0=.002,cfl=.4); w1,w2=d.lines(c,H); L=d.march(c[:,None],np.array([H]),[w2],keep=True); q=d.cone(L[-1][1][...,0],H); n=d.nt
    lx=np.log(q['XC'])/H; e2=lambda f,t:np.real(np.exp(2j*np.pi*np.outer(t,d.k))@np.fft.fft(f,axis=0)/n); eo=lambda f,t:np.real(np.exp(1j*np.pi*np.outer(t,2*d.k+1))@np.fft.fft((f.T*np.exp(-1j*np.pi*d.tau)).T,axis=0)/n)
    sg=np.arange(nt)/nt; T=sg.copy()                         # tau(sigma): t/H=tau-lx, sigma=t/H+al*lx
    for _ in range(300): T=T+.3*(sg-(T-(1-al)*e2(lx,T)))
    W=1-al*np.real(np.fft.ifft(2j*np.pi*np.fft.fftfreq(nt,1/nt)*np.fft.fft(e2(lx,T))))
    XC=e2(q['XC'],T); X=np.array([e2(l[1][0,:,0],T) for l in L])/XC; h=np.array([eo(l[1][1,:,0],T) for l in L]); h0=eo(d.Od@c,T); hC=np.array([eo(z,T) for z in q['h']]); s=S(nt,ne,k,eps,W=W,X1=X1); nx=s.nx; o=np.zeros((nt,nx))
    for i in range(nt):
        x=np.r_[0,X[:,i]]; y=np.r_[h0[i],h[:,i]]; j=x<.97; f=s.x<.9; o[i,f]=make_interp_spline(x[j],y[j],k=7)(s.x[f]); yy=1-s.x[~f]; o[i,~f]=sum(hC[k][i]*yy**k for k in range(len(hC)))
    return s,o
if __name__=='__main__':
    f,out=sys.argv[1:3]; nt,ne,k=map(int,sys.argv[3:6]); eps=float(sys.argv[6]); import time
    if f.startswith('P3'): os.chdir(T); from cross import center_tau; sg,O,H,e=center_tau('sol/%s.npz'%f); w=np.pi*np.arange(1,64,2); c=np.r_[2/512*np.cos(np.outer(w,sg))@O,2/512*np.sin(np.outer(w,sg))@O]
    elif f.startswith('p4'): u=np.load(T+'sol/%s.npz'%f)['u']; c,H=u[:-1],np.exp(u[-1])
    else: os.chdir(T); from dn import from_two; c,H,_=from_two(DN(32,192),'sol/%s.npz'%f)
    s,h=sample(c,H,nt,ne,k,eps); print('W',s.W.min(),s.W.max()); t0=time.time(); h,H,ok=s.newton(h,H); q=s.cone(h,H); print(f,ok,'P %.9f <a> %.9f P(1-a) %.9f flux %.1e'%(2*H,q['am'],q['P1a'],q['flux']),'tails x,t %.1e %.1e'%s.tails(h),'%.0fs'%(time.time()-t0)); from full import save; save('<repo>/feedback/ladder/'+out,s,h,H)
