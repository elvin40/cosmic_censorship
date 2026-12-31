"""Contrast: self-similar interiors (constant drift k, phi_center=k*U). Two top rates in the same class against K=k^2 and the ray-shift symmetry rate 1-K."""
from path import *
def two0(S,H=1.,K=6,nt=12,d=.02):
    G=Grid(nt*H+16,d); s=slice_(S,0,1e-60); h=CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])); xi=G.xi
    bump=lambda l,r:G.cum(np.where((xi>l)&(xi<r),np.exp(-1/np.maximum(1e-9,(xi-l)*(r-xi))),0)); E=[bump(.1,1.4),bump(.6,3.)]; W=[]
    for k in range(nt):
        for j in range(K): E=[G.run(h+1j*EPS*e,H/K,dt=H/K/int(np.ceil(H/K/(.5*d))),store=10**9)[-1][2].imag/EPS for e in E]
        V=np.array([(G.D@e)[:int(4/d)] for e in E]).T
        if k: W.append(np.sort_complex(np.log(np.linalg.eigvals(np.linalg.lstsq(V0,V,rcond=None)[0]).astype(complex))/H)[::-1])
        Ri=np.linalg.inv(np.linalg.qr(V)[1]); E=[E[0]*Ri[0,0],E[0]*Ri[0,1]+E[1]*Ri[1,1]]; V0=np.array([(G.D@e)[:int(4/d)] for e in E]).T
    return W[-1],W[-3]
def j(K):
    k=K**.5; n=480; U=np.arange(n)*P0/n; S=march(k*U,P0,L=40.,dr=k*P0); r=two0(S); a=slice_(S,0,1e-7); return K,'a on C %.5f'%(a['g'][-1]/a['gb'][-1]-1),'rates',np.round(r[0],4),np.round(r[1],4),'1-K %.4f'%(1-K)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:
        for r in p.imap(j,[.05,.1,.2,.3,1/3,.36,.4,.45]): print(*r,flush=True)
