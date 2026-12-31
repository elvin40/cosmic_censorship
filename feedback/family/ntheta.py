"""Outgoing expansion of invariant sections of N: section r=e^{h}, h=sum of Z^k and Z^k*(quadrupole), Z=1-u_+(X), X=x/sqrt r. Maximise min theta_L."""
import numpy as np, sys
from scipy.optimize import minimize
from trap import geom
from ncone import *
ep,cc,sgn=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); nph=int(sys.argv[4]); eq=equator(ep,cc); Ap=eq[0]
S=[gen(ep,cc,f,sgn,1e-7,eq) for f in np.arange(nph)*np.pi/nph]     # phi in [0,pi), x->-x symmetry
def at(s,Z):   # parameter where Z(X)=given
    ts=np.linspace(0,s.t[-1],6000); Y=s.sol(ts); X=Y[1:3]/np.sqrt(Y[0]); z=1-np.einsum('it,ij,jt->t',X,Ap,X); i=np.argmax(z>Z); 
    from scipy.optimize import brentq
    f=lambda t:(lambda y:1-(y[1:3]@Ap@y[1:3])/y[0]-Z)(s.sol(t)); return brentq(f,ts[i-1],ts[i])
Zg=1-np.linspace(.985,.05,18)**2; d=2e-3
P=np.array([[[s.sol(at(s,z+j*d*min(z,1-z)))[:8] for s in S] for j in (-2,-1,0,1,2)] for z in Zg])   # z,stencil,phi,8
hz=d*np.minimum(Zg,1-Zg)
r=P[...,0]; X=P[...,1:3]/np.sqrt(r)[...,None]; ze=P[...,3]/r**2; Z=1-np.einsum('...i,ij,...j',X,Ap,X)
base=np.concatenate([np.ones(r.shape)[...,None],X,ze[...,None]],-1)
# generator direction (past), K-normalised
gd=np.empty(P[:,2,:,:4].shape)
for a in range(len(Zg)):
    for b in range(nph):
        y=P[a,2,b]; g=rhs(ep,cc)(0,y)[:4]; gd[a,b]=g/np.array([y[0],np.sqrt(y[0]),np.sqrt(y[0]),y[0]**2])
def field(q):
    m=len(q)//3; h=0
    x2=X[...,0]**2-X[...,1]**2; xy=2*X[...,0]*X[...,1]
    for k in range(m): h=h+Z**(k+1)*q[3*k]+Z**k*(q[3*k+1]*x2+q[3*k+2]*xy)
    s=np.exp(h); return base*np.stack([s,np.sqrt(s),np.sqrt(s),s*s],-1), s
fr=np.fft.fftfreq(nph,1/nph)*2j; sg=np.array([1,-1,-1,1.])
def dphi(Q):   # x,y antiperiodic on [0,pi)
    ph=np.exp(1j*np.arange(nph)*np.pi/nph); o=np.empty(Q.shape); 
    for c in range(4):
        if sg[c]>0: o[...,c]=np.fft.ifft(np.fft.fft(Q[...,c],axis=-1)*fr,axis=-1).real
        else: w=np.fft.ifft(np.fft.fft(Q[...,c]*np.conj(ph),axis=-1)*fr,axis=-1); o[...,c]=((w+1j*Q[...,c]*np.conj(ph))*ph).real
    return o
def theta(q):
    Q,s=field(q); H=hz[:,None,None]; Q0=Q[:,2]; Qa=(8*(Q[:,3]-Q[:,1])-(Q[:,4]-Q[:,0]))/12/H; Qaa=(-Q[:,4]-Q[:,0]+16*(Q[:,3]+Q[:,1])-30*Q0)/12/H**2; Qb=dphi(Q0); Qbb=dphi(Qb); Qab=dphi(Qa)
    n=Q0.shape[0]*Q0.shape[1]; R=lambda A:A.reshape(n,4); g,G,Ga=geom(R(Q0)[:,:3],ep,cc); e=np.stack([R(Qa),R(Qb)],1); hh=np.einsum('nia,nab,njb->nij',e,g,e); hi=np.linalg.inv(hh)
    acc=np.stack([np.stack([R(Qaa),R(Qab)],1),np.stack([R(Qab),R(Qbb)],1)],1)+np.einsum('nabc,nib,njc->nija',Ga,e,e); HV=np.einsum('nij,nija->na',hi,acc)
    s0=s[:,2]; l=-(gd*np.stack([s0,np.sqrt(s0),np.sqrt(s0),s0**2],-1)).reshape(n,4)      # future generator direction
    tv=-G[:,:,0]*0; tv[:,0]=-1.                                             # any transverse vector; project normal to S
    dot=lambda a,b:np.einsum('na,nab,nb->n',a,g,b); 
    tv=np.column_stack([-np.ones(n)*R(Q0)[:,0],0*l[:,0],0*l[:,0],R(Q0)[:,0]**2/2.]); c=np.einsum('nij,njb,nab,na->ni',hi,e,g,tv); tv=tv-np.einsum('ni,nia->na',c,e)
    lt=dot(l,tv); k=tv-(dot(tv,tv)/(2*lt))[:,None]*l; k=k*(-2/dot(k,l))[:,None]        # g(k,l)=-2; l normalised by l(log r)=-1
    l_r=-l[:,0]/R(Q0)[:,0]; k=k*l_r[:,None]*1.5                              # L_under log(length)=-1, length~r^{3/2}
    th=-np.einsum('na,nab,nb->n',HV,g,k)*1.0; nullerr=np.abs(dot(l,l)/(np.abs(dot(tv,tv))+1)).max(); orth=np.abs(np.einsum('nia,nab,nb->ni',e,g,l)).max()
    return th.reshape(Q0.shape[:2]),nullerr,orth, np.linalg.eigvalsh(hh).min()
if __name__=='__main__':
    t,a,b,c=theta(np.zeros(12)); print('eps',ep,'c',cc,'q sign',sgn,'section r=1: theta_L in',t.min().round(4),t.max().round(4),'null/orth err',a,b,'min eig',c,flush=True)
    def soft(q,T):
        o=theta(q); 
        if not o[3]>0: return 50.
        u=-o[0]; m=u.max(); return m+np.log(np.mean(np.exp((u-m)*T)))/T
    q=np.r_[.45,np.zeros(5),.36,np.zeros(5)]
    for T in (3,10,40,150):
        def fg(q): d=1e-4; I=np.eye(12)*d; return soft(q,T),np.array([(soft(q+i,T)-soft(q-i,T))/2/d for i in I])
        q=minimize(fg,q,jac=True,method='BFGS',options=dict(maxiter=80)).x; t,*_=theta(q); print('  T',T,'min theta_L',t.min().round(4),'max',t.max().round(3),'q',np.round(q,3).tolist(),flush=True)
