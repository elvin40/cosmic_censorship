"""Two-dimensional periodic families with the exact structure of Theorem 1: omega(Lu,v)+omega(u,Lv)=2omega-(y_u y(Lv)-y_v y(Lu)) for every eps, b=-(l.psi)^2/g<=0,
h alternating, L_0 h=h', L_1 h'=h''. Built from: F_0(v,h)=omega(h'-h,v)-y_v y(h'-h), F_0(h',h')=g>0 free; L=1+(Jt-yy^T)^-1 F."""
import numpy as np
from scipy.integrate import solve_ivp
J=np.array([[0,1.],[-1,0]])                       # omega(u,v)=u.J.v
def fam(a1,a3,Y,g,n=1):                             # h=(cos t+a3 cos 3t, a1 sin t), half period pi
    def h(t,d=0):
        c=lambda k:k**d*np.cos(k*t+d*np.pi/2); s=lambda k:k**d*np.sin(k*t+d*np.pi/2); return np.array([c(1)+a3*c(3),a1*s(1)])
    y=np.array([Y,0.])
    def F0(t):
        H=np.array([h(t),h(t,1)]).T; w=h(t,1)-h(t); r=J.T@w-y*(y@w)       # F0(v,h)=v.r ; omega(w,v)=w.J.v
        G=np.array([[h(t)@r,h(t,1)@r],[h(t,1)@r,g]]); Hi=np.linalg.inv(H); return Hi.T@G@Hi
    def L(t,e):
        d=1e-5; dF=(F0(t+d)-F0(t-d))/(2*d); l=dF@h(t); bb=l@h(t,1)                # b(h',.)=F0'(h,.)
        b=np.outer(l,l)/bb; Fe=F0(t)+e*b; return np.eye(2)+np.linalg.solve(J.T-np.outer(y,y),Fe),b,bb,dF
    return h,y,F0,L
def run(a1,a3,Y,g):
    h,y,F0,L=fam(a1,a3,Y,g); T=np.linspace(0,np.pi,60); sb=max(L(t,0)[2] for t in T); r=[]
    for t in T[::7]:
        for e in (0,.4,1):
            l,b,_,dF=L(t,e); r.append(abs(l.T@J+J@l-2*J+np.outer(y,y@l)-np.outer(y@l,y)).max())
        r+= [abs(L(t,0)[0]@h(t)-h(t,1)).max(),1e-3*abs(L(t,1)[0]@h(t,1)-h(t,2)).max(),max(0,np.linalg.eigvalsh(b)[-1])]
    print('a1 %.2f a3 %.2f Y %.2f g %.1f: max b(h\',h\') over t %.3g (<0 needed), structure defects %.1e'%(a1,a3,Y,g,sb,max(r)))
    for e in (0,.1,.25,.5,.75,.9,1.):
        M=np.array([solve_ivp(lambda t,u:L(t,e)[0]@u,(0,np.pi),v,rtol=1e-10,atol=1e-12,method='DOP853').y[:,-1] for v in np.eye(2)]).T; w=np.linalg.eigvals(M); print('   eps %.2f multipliers'%e,np.round(w,6),'rates',np.round(np.log(abs(w))/np.pi,4))
if __name__=='__main__':
    for p in ((1.,.1,2.,8.),(1.,.1,2.,40.),(1.,.1,1.,8.),(1.,.1,.7,8.)): run(*p)
    # damped Hill equation u: q''+2 gam q'+(1+c cos 2t - eps kk)q=0, y=sqrt(2 gam) q, psi=e^t u
    print('damped Hill: neutral alternating psi at eps=0, b=-eps kk q^2'); from scipy.optimize import brentq
    def mult(V0,c,gam,kk,e): return np.linalg.eigvals(np.exp(np.pi)*np.array([solve_ivp(lambda t,u:[u[1],-2*gam*u[1]-(V0+c*np.cos(2*t)-e*kk)*u[0]],(0,np.pi),v,rtol=1e-11,atol=1e-13).y[:,-1] for v in np.eye(2)]).T)
    gam=1.3; c=3.
    for br in ((gam**2+1.0,gam**2+3.),(gam**2-.95,gam**2+1.)):
        V=np.linspace(*br,40); f=lambda v:(lambda w:min(w.real)+1 if abs(w.imag).max()<1e-9 else 1.)(mult(v,c,gam,0,0)); ff=[f(v) for v in V]; i=[i for i in range(39) if ff[i]*ff[i+1]<0]
        for i0 in i: 
            v0=brentq(f,V[i0],V[i0+1]); print(' V0 %.5f'%v0)
            for kk in (.5,1.,2.):
                print('   kk',kk,[ '%.3f:'%e+' '.join('%.4f(%s)'%(np.log(abs(z))/np.pi,'%.2fpi'%(np.angle(z)/np.pi)) for z in mult(v0,c,gam,kk,e)) for e in (0,.1,.5,1.)])
