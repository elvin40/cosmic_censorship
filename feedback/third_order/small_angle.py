"""Small-angle behaviour (th2->0) of M minus phases, for helicity states; explicit scalars from angles, mpmath."""
import mpmath as mp, sympy as sp
from second_closed import *
mp.mp.dps=40
fM=sp.lambdify((a,b,c,u,v,P,d1,d2,pT,qT),Mcl,'mpmath')
def vec(rho,th,ph,sg,h):
    n=[mp.sin(th)*mp.cos(ph),mp.sin(th)*mp.sin(ph),mp.cos(th)]
    et=[mp.cos(th)*mp.cos(ph),mp.cos(th)*mp.sin(ph),-mp.sin(th)];ep=[-mp.sin(ph),mp.cos(ph),0]
    return [-sg*rho]+[sg*rho*x for x in n],[0]+[et[i]+1j*h*ep[i] for i in range(3)]
dot=lambda x,y:-x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]
LL=[-1,0,0,1]   # lower index
def scal(p,e1,q,e2): return (dot(e1,q),dot(e2,p),dot(e1,e2),dot(e1,LL),dot(e2,LL),dot(p,q),dot(p,LL),dot(q,LL),p[0],q[0])
def ray(a,b,c,u,v,P,d1,d2,pT,qT): return -(u*a/d1-P*u**2/d1**2/2)*(-qT*v**2/(2*d2))
def psi(a,b,c,u,v,P,d1,d2,pT,qT): return a*a/(2*P)*(-qT*v**2/(2*d2))
def swap(s): a,b,c,u,v,P,d1,d2,pT,qT=s; return (b,a,c,v,u,P,d2,d1,qT,pT)
if __name__=="__main__":
    for h1,h2,s in [(1,1,1),(1,-1,1),(1,1,-1),(1,-1,-1)]:
        p,e1=vec(mp.mpf(1),mp.mpf('1.1'),mp.mpf('.3'),1,h1)
        for t in ['1e-2','1e-3','1e-4','1e-5']:
            q,e2=vec(mp.mpf('1.7'),mp.mpf(t),mp.mpf('2.1'),s,h2); S=scal(p,e1,q,e2)
            m=fM(*S); r=ray(*S)+ray(*swap(S)); f=psi(*S)+psi(*swap(S))
            print(h1,h2,s,t,"|M|*th %s  |M-ray|*th %s  |M-ray-psi|*th %s  |M-ray-psi(F2)|*th %s"%tuple(mp.nstr(abs(x)*mp.mpf(t),6) for x in (m,m-r,m-r-f,m-r-psi(*S))))
