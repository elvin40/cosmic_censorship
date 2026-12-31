"""All multipliers of the half-period map outside radius exp(<a>H), by block iteration (6 vectors, QR each half period, fit on xi<6).
Path s*phi_center(threshold). Start data: 6 bumps with compact support, so the transported part leaves and only discrete modes remain."""
import sys,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../echoing')); sys.path[:0]=['.','../echoing2']
from path import *
def block(S,d,m=6,nt=13,K=12,X=6):
    n=S['n']; H=P0/2; G=Grid(nt*H+16,d); idx=[(n//2)*k//K for k in range(K+1)]; sl=[slice_(S,i,1e-60) for i in idx]
    hs=[CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])) for s in sl]; t=[i*S['D']-np.log(s['RC']) for i,s in zip(idx,sl)]; xi=G.xi
    bump=lambda l,r:G.cum(np.where((xi>l)&(xi<r),np.exp(-(r-l)**2/np.maximum(1e-9,4*(xi-l)*(r-xi))),0))
    E=np.array([bump(.3*j,1.5+1.3*j) for j in range(m)]).T; c=int(X/d); out=[]; f=lambda E:(G.D@E)[:c]
    Ri=np.linalg.inv(np.linalg.qr(f(E))[1]); E=E@Ri
    for k in range(nt):
        V0=f(E)
        for j in range(K):
            D=t[j+1]-t[j]; dt=D/int(np.ceil(D/(.5*d))); E=np.array([G.run(hs[j]+1j*EPS*E[:,i],D,dt=dt,store=10**9)[-1][2].imag/EPS for i in range(m)]).T
        E=-E; V=f(E); M=np.linalg.lstsq(V0,V,rcond=None)[0]; res=np.linalg.norm(V0@M-V)/np.linalg.norm(V)
        z=np.linalg.eigvals(M).astype(complex); z=z[np.argsort(-abs(z))]; out.append((z,res)); E=E@np.linalg.inv(np.linalg.qr(V)[1])
    return out,H
def job(q):
    c,s,d=q; S=march(s*c,P0,L=60.); a=gap(S)[0]; o,H=block(S,d); r=lambda z:np.round(np.log(abs(z))/H,3); return s,d,a,[r(o[i][0])[:4] for i in (-5,-3,-1)],o[-1][0][:3],o[-1][1]
if __name__=='__main__':
    from multiprocessing import Pool
    c=thr(480)
    with Pool(8) as p:
        for s,d,a,r,z,e in p.imap(job,[(c,s,d) for s in (.2,.5,.8,.9,.95,.98,1.) for d in (.04,.02)],1):
            print('s %.2f d %.2f <a> %.4f 1-<a> %.4f 1.8<a> %.4f | rates (3 iterations):'%(s,d,a,1-a,1.8*a),*r,'| top multipliers',np.round(z,3),'fit residual %.0e'%e,flush=True)
