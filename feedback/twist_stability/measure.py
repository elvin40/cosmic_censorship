"""Section 4, 5: central twist measure T^2=|E|^2+|B|^2 (scale invariant) and torsion integral on t=const sections of the Kasner cone, against growth rates."""
from jets import *
import numpy as np
from math import sqrt,pi
def central(geo,K):
    R=geo.riem(); g=geo.g; vK=[k.v() for k in K]
    Rl=[[[[sum(g[a][m].v()*R[m][b][c][d].v() for m in R4) for d in R4] for c in R4] for b in R4] for a in R4]
    G=[[geo.G[a][b].v() for b in R4] for a in R4]
    E=[[sum(Rl[a][c][b][d]*vK[c]*vK[d] for c in R4 for d in R4) for b in R4] for a in R4]
    k=geo.low(K); H=geo.dform(k); S=geo.star(H); w=[su(K[a]*S[a][b] for a in R4) for b in R4]; Dw=[[q.v() for q in r] for r in geo.D1(w)]
    n2=lambda M:sum(G[a][c]*G[b][d]*M[a][b]*M[c][d] for a in R4 for b in R4 for c in R4 for d in R4)
    lam=sum(K[a].v()*k[a].v() for a in R4)
    # magnetic part: B_ab = (1/2) vol_{ac}^{ef} R_{efbd} K^c K^d
    st=[[[[j(0)]*4 for _ in R4] for _ in R4] for _ in R4]; B=[[0]*4 for _ in R4]
    for b in R4:
        F2=[[j(sum(Rl[e][f][b][d]*vK[d] for d in R4)) for f in R4] for e in R4]; SF=geo.star(F2)
        for a in R4: B[a][b]=sum(SF[a][c].v()*vK[c] for c in R4)
    lw=[q.v() for q in w]; om2=sum(G[a][b]*lw[a]*lw[b] for a in R4 for b in R4)
    kr=sum(Rl[a][b][c][d]*sum(G[a][e]*G[b][f]*G[c][i]*G[d][l]*Rl[e][f][i][l] for e in R4 for f in R4 for i in R4 for l in R4 if G[a][e] and G[b][f] and G[c][i] and G[d][l]) for a in R4 for b in R4 for c in R4 for d in R4 if Rl[a][b][c][d])
    return dict(E2=n2(E),B2=n2(B),Om2=-om2/lam,lam=lam,dKc=max(abs(q.v()) for r in H for q in r),Kr=kr*lam**2, trB=sum(G[a][b]*B[a][b] for a in R4 for b in R4))
print('F(e,c), symmetric center r=1, sigma=-1/4; claim 8(E2-B2)=lam^2 Kretschmann; E2-B2=(8/27)(1-e^2) , E2+B2=(8/27)(1+e^2) if c=0')
for e,c in [(0,0),(1,0),(2,0),(5,0),(1,Q(1,2)),(2,Q(1,5)),(2,Q(1,2)),(2,Q(7,10)),(5,Q(1,2)),(5,Q(4,5))]:
    geo,K,_=fam(e,c,(1,0,0,Q(-1,4))); d=central(geo,K)
    # rate (1-k)/3 of the second mode
    ks=np.roots([-1,0,1-4*float(e)**2,0,4*float(e)**2-4*float(c)**2*(1+float(e)**2)]); k=max(r.real for r in ks if abs(r.imag)<1e-9)
    print(' e',e,'c',c,'dK at center',d['dKc'],'E2',d['E2'],'B2',d['B2'],'check',8*(d['E2']-d['B2'])==d['Kr'],'trB',d['trB'],'Omega^2=|w|^2/|K|^2',d['Om2'],' T=%.4f'%sqrt(d['E2']+d['B2']),' largest rate 0.6667, second %.4f'%((1-k)/3 if e else 0))
def T2(p):   # trace-free part of diag p(1-p); trace is 0 in vacuum
    e=[a*(1-a) for a in p]; m=sum(e)/len(e); return sum((a-m)**2 for a in e)
print('W=max|(p_i-p_j)c_ic_j| (twist coefficient of K off the center)')
print('Kasner: T, rate=max(p_i+p_j-p_k-1), T^2 formula 2|p1p2p3|')
def kas(u): D=1+u+u*u; return (-u/D,(1+u)/D,u*(1+u)/D)
gx,gw=np.polynomial.legendre.leggauss(200)
def torsion(p,n=60):
    """oint|zeta|^2 dA over N cap {t=1}; normal xi/|xi|, support function h=int_0^1 sqrt(sum s^{-2p}xi^2)ds, homogeneous of degree 1"""
    p=np.array(sorted(p,reverse=True)); q=8; y,w=(gx+1)/2,gw/2; lg=q*np.log(y)/(1-p[0])  # log s; factor s^{-2pmax} taken out
    a=np.exp(-2*(p-p[0])*lg[:,None]); ds=w*q/(1-p[0])*y**(q-1); c,wc=np.polynomial.legendre.leggauss(n); tot=0;area=0
    # first octant, graded toward xi_0=0 (axis of largest p) and xi_1=0, where the support function is not smooth
    c,wc=np.polynomial.legendre.leggauss(n); v=(c+1)/2; G6=v**6; J6=3*v**5*wc
    ph=pi/2*G6; wph=pi/2*J6
    for ct,wt in zip(G6,J6):
        st=sqrt(1-ct*ct); X=np.stack([ct*np.ones_like(ph),st*np.sin(ph),st*np.cos(ph)],1)
        om=np.sqrt(np.einsum('si,ni->ns',a,X**2))
        Hs=np.zeros((len(ph),3,3))
        for i in range(3):
            Hs[:,i,i]+=(a[:,i]*ds/om).sum(1)
            for k in range(3): Hs[:,i,k]-=(a[:,i]*a[:,k]*ds/om**3).sum(1)*X[:,i]*X[:,k]
        det=0
        for i,k in((0,1),(0,2),(1,2)): det=det+Hs[:,i,i]*Hs[:,k,k]-Hs[:,i,k]**2   # product of the two tangential eigenvalues
        z2=(p**2*X**2).sum(1)-((p*X**2).sum(1))**2
        tot+=8*wt*(z2*det*wph).sum(); area+=8*wt*(det*wph).sum()
    return tot,area
rows=[('u=%g'%u,kas(u)) for u in(1,1.5,2,3,5,10,30)]+[('scalar (7,1,1)/9',(7/9,1/9,1/9)),('scalar (.3,.35,.35)',(.3,.35,.35)),('scalar (1,1,1)/3',(1/3,)*3)]
for nm,p in rows:
    q=sorted(p); rate=q[1]+q[2]-q[0]-1; t60,t100=torsion(p,60),torsion(p,120)
    print(' %-20s rate %+.4f T %.4f W %.4f rate/T %s  |p1p2p3|*2-T^2 %.1e  oint|zeta|^2/4pi %.5f (n=120: %.5f) area %.4f, %.4f'%(nm,rate,sqrt(T2(p)),max(abs((a-b)*(1-a)*(1-b)) for a in p for b in p),'%.4f'%(rate/sqrt(T2(p))) if T2(p)>1e-9 and abs(sum(p)-1)<1e-9 else '-',abs(2*p[0]*p[1]*p[2])-T2(p),t60[0]/4/pi,t100[0]/4/pi,t60[1],t100[1]))
p=[-1/7]*21+[1/7]*28; print(' D=50: sum p, sum p^2',sum(p),sum(a*a for a in p),'T %.4f'%sqrt(T2(p)),'twist coefficient (p_a-p_b)c_ac_b =',(2/7)*(8/7)*(6/7),'largest rate',2/7+1/7-1)
print('g_j:')
for jj in(1,2,3,10,1000):
    a=-sqrt(2-1/jj); px=a/(2-a); ex=px*(1-px); print('  j',jj,'T %.4f rate %.4f rate/T %.4f'%(sqrt(1.5)*abs(ex),-2*px,-2*px/(sqrt(1.5)*abs(ex))))
