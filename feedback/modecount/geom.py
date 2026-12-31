"""Prediction without fitted number.  Core curve (U,V) read from the background; plateau waves Y_UV=(3/4)Y, invariant under the boost
(U,V)->(L U, V/L), L=2+sqrt3, about the fixed point on C.  Y = sum_m c_m (U/|V|)^(nu_m/2) J_{nu_m}(sqrt(3 U|V|)), nu_m=nu+2 pi i m/log L (regular on C).
Condition: Y=0 on the curve r = X_eff |u|/2 (X_eff from core2.py).  rate = 1+nu log L/H."""
import sys; sys.path.insert(0,'../ladder'); import numpy as np
from full import load; from bessel import D, L0, rates; from scipy.special import loggamma, rgamma; from scipy.optimize import brentq
k0=3**-.5; lam=2+3**.5
def curve(f,lX,cross=.9):
    s,h,H=load('../ladder/'+f+'.npz'); q=s.cone(h,H); t=s.t(H); Z=np.linalg.solve(s.De.toarray()/H-np.eye(s.nt),-2*q['B'][:,0]); g=lambda y:(s.Dt@y)/H
    tr=1/(1-(s.De@np.log(Z))/H); kc=abs(g(h[:,0])*tr)
    i1=np.argmax(abs(h[:,0])); tF=t[np.argmin(q['a'])]
    # front at C that precedes: put t in [tc-H,tc) with tc the turning time of the center after the front tF2=tF+H (or tF)
    tc=tF+cross      # the core meets the front about this time after the front has crossed C
    tt=t.copy(); tt=np.where(tt<tc-H,tt+H,tt); tt=np.where(tt>=tc,tt-H,tt); o=np.argsort(tt); tt=tt[o]; lx=(lX-np.log(2/Z))[o]; kc=kc[o]; a=q['a'][o]
    qs=lambda u:brentq(lambda y:y-.5*np.log(np.cosh(2*y*k0))-u,-60,60)
    s1=tt-(tF-H)           # time since the earlier front at C
    U=np.array([(1-k0)*2*qs(u) if u<H/2 else 2*H+(1+k0)*2*qs(u-H) for u in s1]); rho=-s1+lx+.5*np.log(2); V=U+2*rho; Us=U+2*H/(lam-1)
    return dict(H=H,t=s1,U=Us,V=V,k=kc,lx=lx,tc=tc-tF)
def J(nu,z):          # Bessel function of complex order, z>0 up to about 30
    n=np.arange(90)[:,None]; e=(2*n+nu)*np.log(z/2)-loggamma(n+1); g=np.array([rgamma(nu+j+1) for j in range(90)])[:,None]; return ((-1.)**n*np.exp(e)*g).sum(0)
def sig(c,nu,M,n=48):
    ph=np.linspace(0,1,len(c['t']),endpoint=False); idx=np.linspace(0,len(ph)-1,n).astype(int); U,V=c['U'][idx],-c['V'][idx]; z=np.sqrt(3*U*V); w=np.exp(-nu*L0*(c['t'][idx]-c['t'][0])/c['H'])
    A=np.array([np.exp(.5*(nu+2j*np.pi*m/L0)*np.log(U/V))*J(nu+2j*np.pi*m/L0,z)*w for m in range(-M,M+1)]).T; A=A/np.linalg.norm(A,axis=0)
    R=np.c_[A.real[:, [M]], *[np.c_[A[:,M+m].real,A[:,M+m].imag] for m in range(1,M+1)]] if M else A.real
    R=R/np.linalg.norm(R,axis=0); return np.linalg.svd(R,compute_uv=False)[-1]
if __name__=='__main__':
    for n,f in ((2,'s2r'),(3,'s3'),(4,'s4r'),(5,'s5e')):
        for lX in (.35,):
            for cr in np.arange(.3,2.6,.02):     # crossing: V=-(U-U_b)/lam at the end of the window
                c=curve(f,lX,cr)
                if c['V'][-1]+(c['U'][-1]-2*c['H']*lam/(lam-1))/lam>0: break
            z2=3*c['U']*-c['V']; z=np.sqrt(np.maximum(z2,0)); H=c['H']
            i=np.linspace(0,len(z)-1,17).astype(int); print(n,'H %.3f lX %.2f'%(H,lX),'core meets front %.2f after front'%c['tc'],'mean drift k %.3f'%np.mean(c['k'][:]))
            print('  t',c['t'][i].round(2)); print('  k',c['k'][i].round(2)); print('  V',c['V'][i].round(2)); print('  U',c['U'][i].round(2)); print('  Z',z[i].round(2),'time mean %.2f'%np.trapezoid(z,c['t'])); 
            zm=np.trapezoid(z,c['t'])/(c['t'][-1]-c['t'][0]); print('  mean Z %.3f'%zm,'rates',rates(zm,H).round(3),'measured',D[n][1])
