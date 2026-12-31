"""Independent check on K=1/3. Background in closed form (flat collapsing universe, s in [0,X]), x=s sqrt(2-s), C at s=1.
Discretization: discontinuous Galerkin collocation at Gauss nodes, upwind faces, elements graded to C from both sides. No project code is used.
usage k13.py J k [X_in_s]   (J: innermost element 2^-J)"""
import sys,resource; import numpy as np; from scipy.linalg import expm
J,k=int(sys.argv[1]),int(sys.argv[2]); Xs=float(sys.argv[3]) if len(sys.argv)>3 else 1.; r3=3**.5
inn=[1.,.75]+[2.**-j for j in range(1,J+1)]+[0.]; d=[(a,b) for a,b in zip(inn[:-1],inn[1:])]   # 1-x at element ends
Xmax=Xs*(2-Xs)**.5
if Xs>1: ou=[0.]+[(Xmax-1)*2.**-j for j in range(J,-1,-1)]; d+=[(-a,-b) for a,b in zip(ou[:-1],ou[1:])]
ne=len(d); z,w=np.polynomial.legendre.leggauss(k); z=(1+z)/2; w=w/2; n=ne*k
V=np.polynomial.legendre.legvander(2*z-1,k-1); Vi=np.linalg.inv(V); ev=lambda y:np.polynomial.legendre.legvander(2*np.atleast_1d(y)-1,k-1)@Vi
De=np.array([np.polynomial.legendre.legval(2*z-1,np.polynomial.legendre.legder(np.eye(k)[j]))*2 for j in range(k)]).T@Vi; eL,eR=ev(0.)[0],ev(1.)[0]
Q=np.array([(w*zz)@ev(z*zz) for zz in z])                                   # int_0^zz
dist=np.concatenate([a+(b-a)*z for a,b in d]); x=1-dist; Ln=np.array([a-b for a,b in d]); W=np.concatenate([w*l for l in Ln])
# s from dist: solve s sqrt(2-s)=1-dist, unknown e=1-s: 1-(1-e)sqrt(1+e)=dist, stable form
def inv(D):
    e=np.clip(2*D,-.3,.99)
    for _ in range(80):
        F=lambda e:-np.expm1(np.log1p(-e)+.5*np.log1p(e)); e=np.clip(e-(F(e)-D)/((1-e)*(1+e)**.5*(1/(1-e)-.5/(1+e))),-.34,1-1e-15)
    return e
def geo(D):
    e=inv(np.atleast_1d(np.asarray(D,float))); s=1-e; B=(4-s)/(3*(2-s)**.5); G=4*(2-s)**1.5/(3*(4-3*s)); B1=np.expm1(np.log1p(e/3)-.5*np.log1p(e))   # B-1
    return s,B,G,B1+D                                                         # last: B-x = (B-1)+(1-x)
s,B,G,v=geo(dist); th=r3*s/(4-3*s); thx=r3/((4-3*s)*(2-s)**.5); hx=(r3/2/(2-s)+4*r3/(4-3*s)**2)*2*(2-s)**.5/(4-3*s); h=-r3/2*np.log(2-s)+th
assert abs(v*hx+(G-B)*thx-1/r3).max()<1e-9
I=np.zeros((n,n)); acc=np.zeros(n); D=np.zeros((n,n)); C=None; T=np.zeros((n,n))
for e in range(ne):
    sl=slice(e*k,e*k+k); I[sl]=acc; I[sl,sl]+=Q*Ln[e]; acc=acc.copy(); acc[sl]+=w*Ln[e]; T[sl,sl]=v[sl,None]*De/Ln[e]
    if d[e][1]==0: C=acc.copy(); nC=e*k+k
    f=e if d[e][1]>0 else None                                              # x<1: speed v>0, information from the right
    if d[e][1]>0: vf=geo(d[e][1])[3][0]; lift=vf*eR/(w*Ln[e]); T[sl,sl]-=np.outer(lift,eR); T[sl,slice(e*k+k,e*k+2*k)]+=np.outer(lift,eL)
    if d[e][0]<0: vf=geo(d[e][0])[3][0]; lift=vf*eL/(w*Ln[e]); T[sl,sl]+=np.outer(lift,eL); T[sl,slice(e*k-k,e*k)]-=np.outer(lift,eR)
Id=np.eye(n); A=I/x[:,None]; Th=Id-A; lg=I@(2*thx[:,None]*Th); lgC=C@(2*thx[:,None]*Th); Gl=G[:,None]*lg; gb1=C@Gl
dB=A@Gl-np.outer(B,gb1); dG=Gl-np.outer(G,gb1); L=T+((G-B)/x)[:,None]*Th+hx[:,None]*dB+thx[:,None]*(dG-dB); q=lgC-gb1; y=C; ze=-1/r3; thC=r3; zr=-(C@L)
ps=np.array([np.polynomial.chebyshev.chebval(2*x-1,np.eye(8)[j]) for j in range(8)]).T
print('n',n,'J',J,'k',k,'X',Xmax,'| L(1)=0: %.1e'%abs(L@np.ones(n)).max(),"| q'=(4/3)q-2 zeta dzeta: %.1e"%abs((q@L-4/3*q+2*ze*zr)@ps).max())
Om=A[:nC,:nC].T@(W[:nC]*x[:nC])[:,None]*1. if 0 else A[:nC,:nC].T@((W*x)[:nC,None]*Th[:nC,:nC]); Om=Om-Om.T; Li=L[:nC,:nC]; yi,zi,pi=y[:nC],zr[:nC],ps[:nC]
print("omega'=2omega-(y1y2'-y2y1'): %.1e"%abs(pi.T@(Li.T@Om+Om@Li-2*Om+np.outer(yi,-zi)-np.outer(-zi,yi))@pi).max())
ev_=np.linalg.eigvals(Li); print('interior spectrum, largest real parts:',np.round(np.sort_complex(ev_)[::-1][:6],5),'; 1+kappa=1.3333')
if Xs>1: print('exterior block, largest real parts:',np.round(np.sort_complex(np.linalg.eigvals(L[nC:,nC:]))[::-1][:4],5),'| exterior data act on interior: %.1e'%abs(L[:nC,nC:]).max())
P=expm(L*.25)
def rate(psi,nT=160):
    u=psi-psi[0]; S=0.; o=[]
    for i in range(nT+1): o.append(np.log(abs(q@u))+S); c=abs(u).max(); u=P@(u/c); S+=np.log(c)
    o=np.array(o); return [(o[4*b]-o[4*a])/(b-a) for a,b in((5,10),(10,20),(20,30),(30,40))]
D0=abs(dist)
for nm,psi in [('h',h),('jump at x=.9',(x>.9)*1.),('jump at x=.999',(x>.999)*1.),('sin(log(1-x))',np.sin(np.log(D0)))]+[('(1-x)^-%.1f'%a,D0**-a) for a in(.3,.6,.9)]:
    print('  %-16s rates of q, t in 5-10,10-20,20-30,30-40: '%nm+' '.join('%.4f'%r for r in rate(psi)))
if Xs>1:
    for a in(0.,.25,.5,1.):
        u=np.where(x>1,D0**a,0.); o=[]; F=lambda u:abs(u[(x>1.02)]).max()
        v0=expm(L*4.)@u; v1=expm(L*6.)@u; print('  exterior (x-1)_+^%.2f: collar rate %.4f, predicted %.4f'%(a,np.log(F(v1)/F(v0))/2,1/3-a*2/3))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
