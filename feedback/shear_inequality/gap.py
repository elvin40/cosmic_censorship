"""Spin-weighted form of the gap estimate. f=u+iv, y=-eth f (spin 1), h=1/2 eth eth f (spin 2), hh=(1/2) eth eth(iv-u).
Per Y: lower bound Q=(D^2+H^2)/int|Op hh|, Op=-(1/2)(conj(y) eth + y ethbar)-i curl(Y); |tensor|=sqrt2|spin-2 comp|."""
import numpy as np, sys
from scipy.optimize import minimize, minimize_scalar
from math import factorial as F
nt,nph=28,56; x,wx=np.polynomial.legendre.leggauss(nt); th=np.arccos(x); ph=2*np.pi*np.arange(nph)/nph
def sY(s,l,m):
    if abs(s)>l or abs(m)>l: return np.zeros((nt,nph),complex)
    c,sn=np.cos(th/2),np.sin(th/2); d=0*th   # Goldberg formula
    from math import comb
    for r in range(max(0,m-s),min(l-s,l+m)+1): d=d+comb(l-s,r)*comb(l+s,r+s-m)*(-1.)**(l-r-s)*(c/sn)**(2*r+s-m)
    N=(-1)**m*np.sqrt(F(l+m)*F(l-m)*(2*l+1)/(4*np.pi*F(l+s)*F(l-s)))
    return (N*sn**(2*l)*d)[:,None]*np.exp(1j*m*ph)[None]
W=wx[:,None]*2*np.pi/nph
def basis(L):
    B=[]
    for l in range(2,L+1):
        for m in range(-l,l+1):
            Y=[sY(s,l,m) for s in range(0,4)]; Ym1=None
            B.append((l,m,Y))
    return B
ed=lambda l,s:np.sqrt((l-s)*(l+s+1)); eb=lambda l,s:-np.sqrt((l+s)*(l-s+1))
def fields(a,b,B):   # real functions u,v given by real coefficients (combine m and -m)
    o={k:0 for k in('y','hh','eh','bh','curl')}; H=D=0
    n=len(B); idx={(l,m):i for i,(l,m,_) in enumerate(B)}
    def cplx(c):
        z=np.zeros(n,complex)
        for (l,m),i in idx.items():
            j=idx[(l,-m)]
            z[i]=c[i] if m==0 else ((c[i]+1j*c[j])/2**.5 if m>0 else (-1)**m*(c[j]-1j*c[i])/2**.5)
        return z
    U,Vv=cplx(a),cplx(b)
    for i,(l,m,Y) in enumerate(B):
        f=U[i]+1j*Vv[i]; g=1j*Vv[i]-U[i]; e0,e1,e2=ed(l,0),ed(l,1),ed(l,2)
        o['y']=o['y']-f*e0*Y[1]; q=.5*g*e0*e1; o['hh']=o['hh']+q*Y[2]; o['eh']=o['eh']+q*e2*Y[3]; o['bh']=o['bh']+q*eb(l,2)*Y[1]
        o['curl']=o['curl']-l*(l+1)*Vv[i]*Y[0]
    return o
def Q(c,B,full=False):
    n=len(B); o=fields(c[:n],c[n:],B); H2=2*np.sum(W*abs(o['hh'])**2)
    D2=np.sum(W*abs(o['bh'])**2)      # |div h|^2 = |ethbar h|^2 (tensor norm); checked: (Lam-2)/2*H2
    op=-.5*(np.conj(o['y'])*o['eh']+o['y']*o['bh'])-1j*o['curl'].real*o['hh']
    q=(D2+H2)/(2**.5*np.sum(W*2**.5*abs(op))*1.0) if False else (D2+H2)/np.sum(W*2*abs(op)*abs(1))*2**.5*1.0
    return (q,D2/H2) if full else q
if __name__=='__main__':
    # sup|chihat| >= (D2+H2)/int|T|, T tensor with |T|=sqrt2|op|: (D2+H2)/(sqrt2 int|op|) = value returned
    B=basis(2); n=len(B); i0=[i for i,b in enumerate(B) if b[1]==0][0]
    c=np.zeros(2*n); c[n+i0]=1; print('Y=cos(th)d_phi: Q, D2/H2 =',Q(c,B,True),' expected 3/sqrt2 =',3/2**.5)
    c=np.zeros(2*n); c[i0]=1; print('gradient l=2,m=0:',Q(c,B,True))
    rng=np.random.default_rng(0)
    for L in(2,3,4,5):
        B=basis(L); n=len(B); best=(9,None); rnd=9
        for k in range({2:12,3:8,4:5,5:3}[L]):
            c=rng.normal(size=2*n)*np.repeat([[1.]],2*n,1)[0]*np.tile([1./b[0]**3 for b in B],2)
            rnd=min(rnd,Q(c,B)); s=minimize(Q,c,args=(B,),method='L-BFGS-B',options=dict(maxiter=200)); 
            if s.fun<best[0]: best=(s.fun,s.x)
        print('L',L,'min Q random',round(rnd,4),'optimized',round(best[0],5),'D2/H2',Q(best[1],B,True)[1],'curl share',np.sum(best[1][n:]**2)/np.sum(best[1]**2),flush=True)
    g=lambda t:(t+1)/(.5*(np.sqrt(t-2)+np.sqrt(t))+3**.5)
    s=minimize_scalar(g,bounds=(2,3),method='bounded'); print('Cauchy bound, spin-split:',s.x,s.fun,' old',3/(1+3**.5))
    # refined: weights on t_l=(l(l+1)-2)/2, A=mean 1/t_l, |Y|^2=A, |curl|^2=2+2A
    tl=np.array([(l*(l+1)-2)/2 for l in range(2,60)]); bst=9
    for j in range(1,58):
        for w in np.linspace(0,.6,6001):
            t=2*(1-w)+w*tl[j]; A=(1-w)/2+w/tl[j]; bst=min(bst,(t+1)/(np.sqrt(A)*.5*(np.sqrt(2*t-4)+np.sqrt(2*t))+np.sqrt(2+2*A)))
    print('refined Cauchy bound (two-degree weights):',bst)
