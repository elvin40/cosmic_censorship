"""Exact linearized vacuum equations on diag Kasner (synchronous gauge), one Fourier mode, integrated in t.
No geometric optics is used. Compares the normalized H^k norms with the rate 1-(k-1/2)(1-kappa).
Run: ../.venv/bin/python modes.py"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import erf
def kas(u): D=1+u+u*u; return np.array([-u,1+u,u+u*u])/D
def bg(p,t): return t**p, p/t                      # a_i, H_i
def dR(k,a,h):                                     # delta R^i_j, mixed
    g=1/a**2; ku=g*k; tr=(g*np.diag(h)).sum(); kh=ku@h
    return g[:,None]*.5*((k*ku).sum()*h+np.outer(k,k)*tr-np.outer(k,kh)-np.outer(kh,k))
def q_of(h,hd,a,H): return .5*hd/a[:,None]**2-h/a[:,None]**2*H[None,:]
def cons(k,a,H,h,q):                               # Hamiltonian and momentum constraints
    g=1/a**2; d=g*np.diag(h); tr=d.sum(); K=H.sum(); tq=np.trace(q); ku=g*k
    return np.r_[(k*ku).sum()*tr-ku@h@ku+2*K*tq-2*(H*np.diag(q)).sum(),
                 k@q+.5*k*tr*H-.5*k*(H*d).sum()-k*tq]
SY=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def sm(v):
    M=np.zeros((3,3),complex)
    for x,(i,j) in zip(v,SY): M[i,j]=M[j,i]=x
    return M
def start(p,k,pol):
    a,H=bg(p,1.); w=np.sqrt((k*k).sum()); n=k/w
    e1=np.cross(n,[.3,.5,.81]); e1/=np.linalg.norm(e1); e2=np.cross(n,e1)
    h=(np.outer(e1,e1)-np.outer(e2,e2) if pol==0 else np.outer(e1,e2)+np.outer(e2,e1)).astype(complex)
    hd=1j*w*h; c0=cons(k,a,H,h,q_of(h,hd,a,H))
    # correct (w*h, dh/dt) by the least-norm solution: the correction is O(1/w) relative to the wave
    M=np.array([cons(k,a,H,sm(e[:6])/w,q_of(sm(e[:6])/w,sm(e[6:]),a,H)) for e in np.eye(12)]).T
    sc=np.r_[1/w,1,1,1][:,None]; x=np.linalg.lstsq(M*sc,c0*sc[:,0],rcond=None)[0]
    h=h-sm(x[:6])/w; hd=hd-sm(x[6:])
    return h,q_of(h,hd,a,H)
def E_of(p,k,t,h,q):                               # electric curvature, orthonormal components
    a,H=bg(p,t); e=np.trace(q)*np.diag(H)+H.sum()*q+dR(k,a,h)-(H[:,None]+H[None,:])*q
    return a[:,None]*e/a[None,:]
def run(p,k,pol,ts):
    def f(t,y):
        h=y[:9].reshape(3,3); q=y[9:].reshape(3,3); a,H=bg(p,t)
        return np.r_[(2*a[:,None]**2*q+2*h*H[None,:]).ravel(),(-np.trace(q)*np.diag(H)-H.sum()*q-dR(k,a,h)).ravel()]
    h,q=start(p,k,pol)
    s=solve_ivp(f,(1,ts[-1]),np.r_[h.ravel(),q.ravel()],method='DOP853',t_eval=ts,rtol=1e-9,atol=1e-12)
    out=[]
    for t,y in zip(ts,s.y.T):
        h=y[:9].reshape(3,3); q=y[9:].reshape(3,3); a,H=bg(p,t); w=np.sqrt((k*k/a**2).sum())
        hn=np.linalg.norm(h/np.outer(a,a)); En=np.linalg.norm(E_of(p,k,t,h,q))
        out.append((w,En,hn,np.abs(cons(k,a,H,h,q)).max()/(w*w*np.abs(h/np.outer(a,a)).max())))
    return np.array(out)
def rates(p,k,pol,T,orders):
    ts=np.exp(-np.linspace(0,T,9)); o=run(p,k,pol,ts); c=(1-p).sum(); w,E,hn,cn=o.T
    lg=lambda kk:.5*np.log(ts**(-c)*(ts*w)**(2*(kk-2))*(ts**2*E)**2)   # log of normalized H^{k-2} norm of curvature
    return [(lg(kk)[-1]-lg(kk)[0])/T for kk in orders],(E/(w*w*hn)).min(),(E/(w*w*hn)).max(),cn.max(),np.log(w[-1]/w[0])/T
if __name__=='__main__':
    print('1. normalized curvature norm in H^{k-2}, measured log growth rate | formula; wave vector N*(direction)')
    for name,p,dirs,T in [('Kasner u=1',kas(1),[(0,0,1),(0,.6,.8),(.02,.3,.95),(1,0,0)],4.),('Kasner golden',kas((1+5**.5)/2),[(0,0,1),(.02,.1,.99)],4.),
                          ('Kasner u=3',kas(3.),[(0,0,1)],4.),('flat, p=0',np.zeros(3),[(0,0,1),(.3,.5,.8)],3.)]:
        for d in dirs:
            k=np.array(d,float)*1000; ok=(1.4,1.6,2,3) if p.sum()==0 else (3,3.4,3.6,4)
            for pol in (0,1):
                r,lo,hi,cn,kap=rates(p,k,pol,T,ok)
                # |a|^2 w vol = const, with the finite-time mean kappa
                form=[.5*(1-p).sum()+.5*p.sum()-.5*kap-kk*(1-kap) for kk in ok]
                print('  %-13s dir %-16s pol %d kappa(T)=%.4f | '%(name,d,pol,kap)+'; '.join('k=%.1f %+.4f|%+.4f'%(a,b,c) for a,b,c in zip(ok,r,form))+' | E/(w^2 h) in [%.3f,%.3f] | constraints %.0e'%(lo,hi,cn))
    print('   (.5*sum(1-p)+.5*sum(p)-.5*kappa-k(1-kappa) = 1-(k-1/2)(1-kappa) in both cases; flat: 3/2-k)')
    print('2. localized packets at Kasner (-1,2,2)/3, unit norm in H^k at t=1, centre on the ray of N, width N^{-1/2}:')
    print('   sup over stages of the normalized norm inside the box |y_i|<=4 (D); sup grows with N iff no uniform bound')
    Ls=np.array([4,8,12,16,20,24.])
    for sg in (1.,1.4,1.6,2.):
        sup=[]
        for L in Ls:
            N=10**L; t=np.exp(-np.linspace(0,60,6001)); w2=.5/N
            # theta(k,t)=int_t^1 sqrt(k1^2 t^{2/3}+(k2^2+k3^2)t^{-4/3}); second derivatives at k=N e3 (dispersion)
            d1=(1-t**(7/3))/(7/3)/N; d2=3*(1-t**(1/3))/N   # d2theta/dk1^2 = int t^{2/3}t^{2/3}/N, d2theta/dk2^2 = int t^{-2/3}/N
            W1=np.sqrt(w2+d1**2/(4*w2)); W2=np.sqrt(w2+d2**2/(4*w2)); W3=np.sqrt(w2)+0*t
            fr=lambda W,c,ex:.5*(erf((4-c)*t**ex/W/2**.5)+erf((4+c)*t**ex/W/2**.5))
            frac=fr(W1,0,4/3)*fr(W2,0,1/3)*fr(W3,3,1/3)
            sup.append(.5*np.log(frac)+np.log(1/t)*(1-(2+sg-.5)/3))
        m=[s.max() for s in sup]
        print('   sigma=%.1f  log10 sup: '%sg,' '.join('%.3f'%(x/np.log(10)) for x in m),'| slope in log10 N: %.4f | predicted (3/8)*max(rate,0) = %.4f'%((m[-1]-m[-2])/np.log(10)/4,.375*max(0,1-(1.5+sg)/3)))
