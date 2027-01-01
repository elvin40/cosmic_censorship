"""Complex expansion rho of the repeated principal null direction k=n+e, in units of N, as a function of the state."""
import numpy as np, sympy as sp, typeIII as T
from typeIII import C
xs=T.v; fG=[[[sp.lambdify(xs,C.G[i][j][k],'numpy') for k in range(3)] for j in range(3)] for i in range(3)]; fK=sp.lambdify(xs,C.Km,'numpy')
fE=sp.lambdify(xs+list(C.dz),C.E,'numpy'); fB=sp.lambdify(xs+list(C.dz),C.B,'numpy')
def mvec(x,root):
    d=T.V(x,root)[:4]; Q=np.array(fE(*x,*d),complex)+1j*np.array(fB(*x,*d),complex); q2=Q@Q
    return q2[:,np.argmax(abs(q2).sum(0))]
def evec(x,root,sg,mv=mvec):
    m=mv(x,root); e=np.cross(m.real,m.imag); return sg*e/np.linalg.norm(e)
def rho(x,root,sg,mv=mvec,V=T.V):
    e=evec(x,root,sg,mv); a=V(x,root); h=1e-5; f=lambda y:evec(y,root,sg,mv)
    Ye=(8*(f(x+h*a)-f(x-h*a))-(f(x+2*h*a)-f(x-2*h*a)))/(12*h)
    G=np.array([[[float(fG[i][j][k](*x)) for k in range(3)] for j in range(3)] for i in range(3)]); K=np.array(fK(*x),float)
    W=-K.copy()                    # W_ji=nabla_j k_i
    for j in range(3):
        for i in range(3): W[j,i]+=(Ye[i] if j==0 else 0)-sum(G[j][i][l]*e[l] for l in range(3))
    b=np.cross(e,[.3,.5,.81]); b/=np.linalg.norm(b); c=np.cross(e,b); m=(b+1j*c)/np.sqrt(2)
    return m@W@m, m.conj()@W.T@m    # shear, rho
if __name__=='__main__':
    rng=np.random.default_rng(1)
    def Dpm(f,x,root):
        a,b=T.V(x,root),T.U(x,root); h=1e-4; D=lambda u:(8*(f(x+h*u)-f(x-h*u))-(f(x+2*h*u)-f(x-2*h*u)))/(12*h); return D(b+a),D(b-a)
    for t in range(5):
        x=np.r_[rng.normal(size=4),abs(rng.normal())+.2]
        for root in(1,-1):
            for sg in(1,-1):
                sh,r=rho(x,root,sg); 
                if abs(sh)<1e-6:
                    g=lambda y:rho(y,root,sg)[1]; dp,dm=Dpm(g,x,root); print(np.round(x,2),'root',root,'sign',sg,'shear',f'{abs(sh):.0e}','rho',np.round(r,5),'D+ ln|rho|',np.round((dp/r).real,4),'D- ln|rho|',np.round((dm/r).real,4),'e',np.round(evec(x,root,sg),3))
    # type N states
    for t in range(5):
        S=rng.normal()+1j*rng.normal(); s=abs(rng.normal())+.2; Zp=1-s/S-1/S**2; Zm=np.conj(1+s*S-S**2); z=(Zp+Zm)/2; J=(Zp-Zm)/2; x=np.array([z.real,z.imag,J.real,J.imag,s])
        r=abs(S)**2; gg=s*S.real-r+1
        def mvN(y,root,M=None):
            A,B1,B2,_,_=T.fq(*y,0,0,0,0); return np.array([A,B1,B2],complex)
        def VN(y,root):
            A,B1,B2,_,_=T.fq(*y,0,0,0,0); q0=T.fq(*y,0,0,0,0); M=[]
            for i in range(4):
                e=[0]*4; e[i]=1; q=T.fq(*y,*e); M.append([q[3]-q0[3],q[4]-q0[4]])
            M=np.array(M).T; rr=np.array([(B1**2-B2**2)/A/2-q0[3],B1*B2/A-q0[4]]); d=np.linalg.solve(np.r_[M.real,M.imag],np.r_[rr.real,rr.imag]); return np.r_[d,y[4]*(y[0]*y[2]+y[1]*y[3])/2]
        for sg in(1,-1):
            sh,rh=rho(x,1,sg,mvN,VN); print('type N sigma',np.round(S,3),'s',round(s,3),'sign',sg,'shear',f'{abs(sh):.0e}','rho',np.round(rh,5),'g/(1+r)',round(gg/(1+r),5),'e',np.round(evec(x,1,sg,mvN),3),'(1-r)/(1+r)',round((1-r)/(1+r),3))
