"""Floating point approximate solution of the interior with central field s*phi_c (no rigor here).
Coordinates U (periodic) and l=V-U. R=r/|u|, Q=dR/dl, nu=-dr/du, K=(g-gb)/(2R)=a nu/R, G=g/2=nu+R K, th=h-ph.
R_l=Q, nu_l=K Q, (R^2K)_l=G th^2 Q, (R ph)_l=h Q, (d_l-d_U)h=-K th, (d_l-d_U)log Q=K-1; h=ph=s phi_c, nu=Q=1/2, R=K=0 at l=0.
Panels in l with Chebyshev points; Picard iteration; Fourier in U."""
import numpy as np
from fractions import Fraction as F
OMn,OMd=119513,65536                      # omega = OMn/OMd exactly; period P=2 pi/omega
OM=OMn/OMd; P=2*np.pi/OM; HP=P/2
# phi_c = sum a_k cos(k om U)+b_k sin(k om U), k=1,3,5,7,9, units 1e-4
AB={1:(-4276,-17882),3:(1305,2147),5:(-515,-417),7:(200,68),9:(-74,2)}
def phic(U): return sum((a*np.cos(k*OM*U)+b*np.sin(k*OM*U))*1e-4 for k,(a,b) in AB.items())
def cheb(n):
    k=np.arange(n+1); x=-np.cos(np.pi*k/n); T=np.cos(np.arange(n+1)[None]*np.arccos(np.clip(x,-1,1))[:,None]); Ti=np.linalg.inv(T)
    # integration matrix from -1: values -> values
    I=np.zeros((n+1,n+1))
    for j in range(n+1):
        c=np.zeros(n+1); c[j]=1; ci=np.polynomial.chebyshev.chebint(c,lbnd=-1); I[:,j]=np.polynomial.chebyshev.chebval(x,ci)
    return x,T,Ti,I@Ti
def solve(ss,edges,n=16,Nu=128,N=None,it=60,tol=1e-15,verbose=False):
    """returns list of panels: dict of arrays [s,l,U]"""
    ss=np.atleast_1d(ss); U=np.arange(Nu)*P/Nu; x,T,Ti,I=cheb(n); kk=np.fft.rfftfreq(Nu,1/Nu)*OM; N=N or Nu//3
    m=len(ss); st=dict(h=ss[:,None]*phic(U)[None],q=np.full((m,Nu),np.log(.5)),R=np.zeros((m,Nu)),nu=np.full((m,Nu),.5),Rp=np.zeros((m,Nu)),R2K=np.zeros((m,Nu))); out=[]
    cut=(np.arange(Nu//2+1)<=N)
    integ=lambda f,w:np.einsum('ij,sjk->sik',I*w,f)
    for a,b in zip(edges[:-1],edges[1:]):
        w=(b-a)/2; l=a+w*(x+1); ph=np.exp(1j*kk[None,:]*(l-a)[:,None])
        def chi(f0,src):                                             # (d_l-d_U) f=src
            s=np.fft.rfft(src,axis=-1)*cut; return np.fft.irfft(ph[None]*(np.fft.rfft(f0,axis=-1)[:,None]*cut+integ(s*ph.conj()[None],w)),Nu,axis=-1)
        K=np.zeros((m,n+1,Nu)); th=K.copy(); old=None
        for i in range(it):
            h=chi(st['h'],-K*th); q=chi(st['q'],K-1.); Q=np.exp(q); R=st['R'][:,None]+integ(Q,w); D=np.where(R>1e-13,R,1.)
            Rp=st['Rp'][:,None]+integ(h*Q,w); p=np.where(R>1e-13,Rp/D,h); th=h-p; nu=st['nu'][:,None]+integ(K*Q,w)
            R2K=st['R2K'][:,None]+integ((nu+R*K)*th**2*Q,w); K=np.where(R>1e-13,R2K/D**2,0.)
            e=1. if old is None else max(abs(K-old[0]).max(),abs(h-old[1]).max()); old=(K,h)
            if not np.isfinite(e): return None
            if e<tol*10: break
        st=dict(h=h[:,-1],q=q[:,-1],R=R[:,-1],nu=nu[:,-1],Rp=Rp[:,-1],R2K=R2K[:,-1]); out.append(dict(a=a,b=b,l=l,h=h,Q=Q,R=R,ph=p,nu=nu,K=K,it=i,e=e))
        if verbose: print('%.3f-%.3f it %d e %.1e'%(a,b,i,e))
    return out
if __name__=='__main__':
    import time
    U=np.linspace(0,P,20001); print('P',P,'M',abs(phic(U)).max(),'1/M',1/abs(phic(U)).max())
    c=np.load('../examples/thr_center480.npy'); u=np.arange(480)/480*P; print('distance to threshold field',abs(phic(u)-c).max())
    for s in (.457,.7,1.):
        t=time.time(); o=solve(s,np.arange(0,10.01,.25),16,192); 
        print('s',s,'time %.1f'%(time.time()-t),'max it',max(p['it'] for p in o),max(p['e'] for p in o))
        x,T,Ti,I=cheb(16)
        for j in (0,1,3,7,15,23,31,39):
            p=o[j]; r=[]
            for f in 'hK':
                C=np.einsum('ij,jk->ik',Ti,np.fft.fft(p[f][0],axis=-1)/192); r+=[ '%s: U-harm 15/25/35/45 %.0e %.0e %.0e %.0e  l-deg 8/12/16 %.0e %.0e %.0e'%((f,)+tuple(abs(C[:,k]).sum()+abs(C[:,k+1]).sum() for k in (15,25,35,45))+tuple(abs(C[k]).sum() for k in (8,12,16)))]
            print('l=%.2f R %.4f..%.4f a max %.3f'%(p['b'],p['R'][0,-1].min(),p['R'][0,-1].max(),(p['R']*p['K']/p['nu']).max()),*r)
