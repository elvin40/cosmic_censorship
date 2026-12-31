"""Test of Theorem A: spectral radius over one boost of the limit operator dy/dU=(3/4) int_{V_c(U)}^V y dV' for the measured core curve scaled to size H.
tau=log U, v=UV: w_tau + v w_v=(3/4) int_{v_c(tau)}^v w dv'; v_c periodic in tau with period log L.  Exact control: v_c constant=-Z^2/3, exponent (nu+1) log L, j_{nu,1}=Z (y=Y_V has one power of L more than Y; it is subtracted)."""
import json,numpy as np,sys; from scipy.special import jv; from scipy.optimize import brentq; lL=np.log(2+3**.5)
def expo(vc,N=1600,M=500,it=3):
    lo=vc.min(); v=np.linspace(lo,0,N); h=v[1]-v[0]; dt=lL/M; w=np.ones(N); src=v*np.exp(-dt); s=0
    P=np.arange(M+1)/M; C=np.interp(P,np.linspace(0,1,len(vc)),vc); rate=lambda q,c:.75*h*np.cumsum(np.where(v>=c,q,0))*(v>=c)
    for j in range(it*M):
        c0,c1=C[j%M],C[j%M+1]; f0=rate(w,c0); a=np.interp(src,v,w+dt*f0)*(v>=c1); w=np.interp(src,v,w+dt/2*f0)*(v>=c1)+dt/2*rate(a,c1); m=w.max(); w/=m
        if j>=(it-1)*M: s+=np.log(m)
    return s
if __name__=='__main__':
    for Z in (7.74,15.57,40.): e=[expo(np.full(9,-Z*Z/3),N,M) for N,M in ((800,250),(1600,500),(3200,1000))]; nu=brentq(lambda n:jv(n,Z),Z-2.55*Z**(1/3),Z); print('control Z %.2f exponent/log L'%Z,np.round(np.array(e)/lL-1,3),'Bessel %.3f'%nu)
    r=json.load(open('out/p6.json')); T=np.array(r['curve_T_over_H']); x=np.array(r['curve_rho_over_H']); U,V=T-x,T+x; g=np.linspace(0,1,161); vc=np.interp(np.log(U[0])+g*np.log(U[-1]/U[0]),np.log(U),U*V)
    for H in (11.18,22.4,44.7,89.4,178.8): e=expo(vc*H*H,3200 if H<100 else 6400,1000 if H<100 else 2000); print('core curve of solution 6 scaled to H=%.1f: 1+exponent/H = %.4f; limit by Theorem A 3.630; (limit-value)*H^(2/3) = %.3f'%(H,1+(e-lL)/H,(3.630-1-(e-lL)/H)*H**(2/3)),flush=True)
