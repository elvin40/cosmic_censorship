"""Path of alternating interiors s*phi_center(threshold), 0<s<=1: <a>, two largest rates in the class of bounded d_xi(delta h), and inf of 2a-a'=a(1-a)+(1+a)zeta^2 on C.
Also the 36 rough interiors: inf of 2a-a'."""
import sys,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../echoing')); sys.path.insert(0,'.')
from rates import *
def two(S,a,d=.02,K=12,nt=9):
    n=S['n']; P=S['P']; H=P/2; G=Grid(nt*H+16,d); idx=[(n//2)*k//K for k in range(K+1)]; sl=[slice_(S,i,1e-60) for i in idx]; hs=[CubicSpline(s['xi'],s['h'])(np.minimum(G.xi,s['xi'][-1])) for s in sl]; t=[i*S['D']-np.log(s['RC']) for i,s in zip(idx,sl)]; xi=G.xi
    bump=lambda l,r:G.cum(np.where((xi>l)&(xi<r),np.exp(-1/np.maximum(1e-9,(xi-l)*(r-xi))),0)); E=[bump(.1,1.4),bump(.6,3.)]; W=[]
    for k in range(nt):
        for j in range(K):
            D=t[j+1]-t[j]; E=[G.run(hs[j]+1j*EPS*e,D,dt=D/int(np.ceil(D/(.5*d))),store=10**9)[-1][2].imag/EPS for e in E]
        E=[-e for e in E]; V=np.array([(G.D@e)[:int(4/d)] for e in E]).T
        if k: M=np.linalg.lstsq(V0,V,rcond=None)[0]; W.append(np.sort_complex(np.log(np.linalg.eigvals(M).astype(complex))/H)[::-1])
        q=np.linalg.qr(V)[1]; Ri=np.linalg.inv(q); E=[E[0]*Ri[0,0],E[0]*Ri[0,1]+E[1]*Ri[1,1]]; V0=np.array([(G.D@e)[:int(4/d)] for e in E]).T
    return W[-1],W[-3]
def gap(S): C=cone(S); a,z=C['a'],C['ze']; k=np.fft.fftfreq(len(a),1/len(a))*2j*np.pi/S['P']; da=np.real(np.fft.ifft(k*np.fft.fft(a))); return a.mean(),a.max(),(2*a-da).min(),(a*(1-a)+(1+a)*z*z).min(),abs(da-(1+a)*(a-z*z)).max()
def thr(n):
    from importlib import import_module; sys.path.insert(0,'../floquet_count'); c=import_module('common'); B,St=c.bgrun(c.TAGS[0],128,Tend=8.); T=np.array([-np.log(B.us-s[0]) for s in St]); f=np.array([s[2][0] for s in St]); H=P0/2; U=np.arange(n)*P0/n
    k=CubicSpline(T,f); g=lambda u:.5*(k(4.+u)-k(4.+u+H)); return np.r_[g(U[:n//2]),-g(U[:n//2])]
def job(q):
    c,s,d=q; S=march(s*c,P0,L=40.)
    if S is None: return s,d,'no interior'
    g=gap(S); r=two(S,g[0],d); return s,d,'<a> %.4f max a %.3f min(2a-a\') %.4f (from identity %.4f, identity error %.0e)'%g,'rates per t',np.round(r[0],3),'earlier',np.round(r[1],3)
def rough(s): P,c=center_of(s,480); return (s,)+gap(march(c,P,L=60.))
if __name__=='__main__':
    from multiprocessing import Pool
    c=thr(480)
    with Pool(8) as p:
        for r in p.imap(rough,range(36)): print('rough %d <a> %.4f max a %.3f min(2a-a\') %.4f %.4f err %.0e'%r,flush=True)
        for r in p.imap(job,[(c,s,d) for s in (.1,.2,.3,.4,.5,.6,.7,.8,.85,.9,.95,.98,1.,1.02,1.05,1.1) for d in (.04,.02)],1): print(*r,flush=True)
