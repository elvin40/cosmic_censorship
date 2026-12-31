"""Eigenvectors: (1) weak end: top mode against D=w-w_xi (ECHOING 1.5). (2) s=1: second mode against the ray-shift field (1-x)d_x(x h_x).
(3) cone data of weak interiors in the form of Cicortas-Kehle Def. 2.1: kappa=<zeta^2>, sup|zeta|/sqrt(kappa), sup|theta|/sqrt(kappa), drift of phi."""
from mults import *
def modes(s,c,d=.02,m=6,nt=13,K=12,X=5,H=P0/2):
    S=march(s*c,P0,L=60.); n=S['n']; G=Grid(nt*H+16,d); idx=[(n//2)*k//K for k in range(K+1)]; sl=[slice_(S,i,1e-60) for i in idx]
    hs=[CubicSpline(q['xi'],q['h'])(np.minimum(G.xi,q['xi'][-1])) for q in sl]; t=[i*S['D']-np.log(q['RC']) for i,q in zip(idx,sl)]; xi=G.xi
    bump=lambda l,r:G.cum(np.where((xi>l)&(xi<r),np.exp(-(r-l)**2/np.maximum(1e-9,4*(xi-l)*(r-xi))),0)); E=np.array([bump(.3*j,1.5+1.3*j) for j in range(m)]).T; q=int(X/d); f=lambda E:(G.D@E)[:q]
    for k in range(nt):
        E=E@np.linalg.inv(np.linalg.qr(f(E))[1]); V0=f(E)
        for j in range(K):
            D=t[j+1]-t[j]; dt=D/int(np.ceil(D/(.5*d))); E=np.array([G.run(hs[j]+1j*EPS*E[:,i],D,dt=dt,store=10**9)[-1][2].imag/EPS for i in range(m)]).T
        E=-E
    M=np.linalg.lstsq(V0,f(E),rcond=None)[0]; z,U=np.linalg.eig(M); o=np.argsort(-abs(z)); V=np.real(V0@U[:,o[:2]]); w=(G.D@hs[0])[:q]; wx=(G.D@(G.D@hs[0]))[:q]; x=G.x[:q]
    hx=w/np.exp(-xi[:q]); sym=np.exp(-xi[:q])*hx+x*(wx+w)      # (1-x)(h_x+x h_xx), h_xx=e^{2xi}(w_xi+w); times (1-x): e^{xi}
    sym=w+x*np.exp(xi[:q])*(wx+w)
    ang=lambda a,b:np.degrees(np.arccos(min(1,abs(a@b)/np.linalg.norm(a)/np.linalg.norm(b)))); return np.log(abs(z[o[:2]]))/H,ang(V[:,0],w-wx),ang(V[:,0],w),ang(V[:,1],sym),ang(V[:,1],w-wx)
if __name__=='__main__':
    c=thr(480)
    for s in (.05,.1,.2,1.): r=modes(s,c); print('s %.2f rates'%s,np.round(r[0],3),'angle(top,w-w_xi) %.2f  angle(top,w) %.2f | angle(second,ray shift) %.2f deg (against w-w_xi %.1f)'%r[1:],flush=True)
    for s in (.05,.1,.2): C=cone(march(s*c,P0,L=60.)); k=(C['ze']**2).mean(); print('s %.2f <a> %.6f kappa %.6f sup|zeta|/sqrt %.3f sup|theta|/sqrt %.3f osc phi/sqrt %.3f sup a/kappa %.3f theta(end) vs periodic %.1e'%(s,C['a'].mean(),k,abs(C['ze']).max()/k**.5,abs(C['th']).max()/k**.5,np.ptp(C['ph'])/k**.5,C['a'].max()/k,abs(C['th']-C['th_end']).max()/k**.5),flush=True)
