"""Independent reproduction of the instantaneous cone margins on the threshold solution.
Q_c(h)[f]=<h^,f>^2/N(h^)-c^2 N(f^), hat = orthogonal to translation v(h). The time derivative of the form is a central difference of the matrix Q_c along h -> h +- eps F(h) (no formula of
AMPLITUDE_CONE.md is used); f moves with the complex-step linearization L. Margin M(c)=max_s min eig of (Q'-2sQ) relative to N on polynomials of degree<=deg modulo constants and v."""
import sys,os; sys.dont_write_bytecode=True; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1')
sys.path[:0]=['../delay_direction','..']; import numpy as np, scipy.linalg as sl
from scipy.optimize import minimize_scalar; from multiprocessing import get_context
from spectrum import bgrun,state; from lib import HE; from evo import Ops
y,wq=np.polynomial.legendre.leggauss(200); y,wq=(y+1)/2,wq/2
def F(o,h): b,g,gb=o.geo(h); return (gb/gb[-1]-o.x)*(o.D@h)+(g-gb)/gb[-1]*b
def vt(o,h): b,g,gb=o.geo(h); return .5*gb*(o.D@h)+.5*(g-gb)*b
def forms(o,h,w):
    S=np.sqrt(wq*w)[:,None]*(o.ev(np.eye(o.N),y)@o.D); N=S.T@S; v=vt(o,h); Nv=N@v; Nh=N-np.outer(Nv,Nv)/(v@Nv); a=Nh@h; return np.outer(a,a)/(h@a),Nh,N,v
def margins(a):
    h,M,deg,w,cs=a; o=Ops(M); L=np.array([F(o,h+1e-30j*e).imag/1e-30 for e in np.eye(M)]).T; f=F(o,h); e=1e-4
    A0,B0,N,v=forms(o,h,w); Ap,Bp,_,_=forms(o,h+e*f,w); Am,Bm,_,_=forms(o,h-e*f,w); dA=(Ap-Am)/2/e+A0@L+L.T@A0; dB=(Bp-Bm)/2/e+B0@L+L.T@B0
    V=np.polynomial.legendre.legvander(2*o.x-1,deg)[:,1:]; V=V-np.outer(v,v@N@V)/(v@N@v); g,U=np.linalg.eigh(V.T@N@V); k=g>1e-11*g[-1]; Z=V@U[:,k]/np.sqrt(g[k])
    p=lambda X:Z.T@X@Z; A0,B0,dA,dB=map(p,(A0,B0,dA,dB)); r=[]
    for c in cs:
        q=minimize_scalar(lambda s:-np.linalg.eigvalsh(dA-c*c*dB-2*s*(A0-c*c*B0))[0],bounds=(-20,40),method='bounded'); r.append((-q.fun,q.x))
    return r
CG=np.arange(.2,.96,.025)
def loop(m,t,y0,dl,j0):                          # one period of (c^2)'=M-dl from phase j0, RK2, linear interpolation
    n=len(m)-1; Y=y0; path=[]
    for a in range(n):
        i=(j0+a)%n; path.append((i,Y**.5)); d=(t[i+1]-t[i])/6
        for u in range(6):
            f=lambda Y,z:(1-z)*np.interp(Y**.5,CG,m[i])+z*np.interp(Y**.5,CG,m[i+1])-dl; k=f(Y,u/6); Y1=Y+d*k
            if not .045<Y1<.9: return -1,path
            Y+=d/2*(k+f(Y1,(u+1)/6))
    return Y-y0,path
if __name__=='__main__':
    B,St=bgrun('200_0.35_3.0',128,Tend=7.8); P=get_context('fork').Pool(8)
    WT={'x(1-x)':y*(1-y),'x^1.5(1-x)^2':y**1.5*(1-y)**2}; ph=(4.0,4.43,4.86,5.29); cs=(.45,.55,.65,.72)
    for nm,w in WT.items():
        for T in ph:
            print(nm,'T %.2f'%T,'c',cs,' | '.join('M%d deg%d: '%(M,dg)+' '.join('%+.3f'%q[0] for q in margins((state(B,St,T,M)[1],M,dg,w,cs))) for M,dg in ((48,16),(64,24),(96,36))),flush=True)
        for M,dg,NT in ((48,16,36),(64,24,72)):
            S=[state(B,St,T,M) for T in 4.0+np.arange(NT+1)*HE/NT]; t=np.array([-np.log(q[2]) for q in S]); R=np.array(P.map(margins,[(q[1],M,dg,w,CG) for q in S])); m,s=R[:,:,0],R[:,:,1]; best=(-1,)
            for j0 in range(0,NT,NT//9):
                for c in np.arange(.35,.86,.05):
                    if loop(m,t,c*c,0,j0)[0]<=0: continue
                    a,b=0,1.
                    for _ in range(25):
                        z=(a+b)/2
                        if loop(m,t,c*c,z,j0)[0]>0: a=z
                        else: b=z
                    if a>best[0]: best=(a,c,j0)
            if best[0]<0: print(nm,M,dg,'no periodic c'); continue
            pa=sorted(loop(m,t,best[1]**2,best[0],best[2])[1]); cc=[p[1] for p in pa]; sm=[np.interp(c,CG,s[i]) for i,c in pa]; print(nm,'M %d deg %d phases %d: delta %.3f, c in [%.2f,%.2f], mean s %.2f; constant c: worst phase best margin %.3f, best constant c %.3f; fraction of phases with max_c M<0: %.2f'%(M,dg,NT,best[0],min(cc),max(cc),np.sum(np.array(sm)*np.diff(t))/(t[-1]-t[0]),m.max(1).min(),m.min(0).max(),(m.max(1)<0).mean()),flush=True)
