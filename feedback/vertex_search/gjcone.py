"""Past cone of g_j (exact ODE) and outgoing expansion of invariant sections. g=-A du dv+B dz^2+C dphi^2, N: z=v^m zeta(chi), u/v=w^2, w=tan(chi/2), rho/eta=cos(chi)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from coneN import chebD
def setup(j,nt=61):
    a=-np.sqrt(2-1/j); k=1/(j*(2-a)); c=(2-2*a)/(2-a); m=c/k
    S=lambda u,v:u**j+v**j; A=lambda u,v:S(u,v)**(2*a*a-2*a); B=lambda u,v:S(u,v)**(2*a); C=lambda u,v:S(u,v)**(-2*a)*(v**(2*j)-u**(2*j))**2/(4*j*j*2**(2*a*a-4*a+2*0)) 
    F=lambda w:A(w*w,1.)/B(w*w,1.)
    # C normalised by regularity at the axis below
    beta=np.sqrt(F(0.)/(2*m-1)); w0=1e-4
    f=lambda w,y:[m*y[0]/w-np.sqrt(max(m*m*y[0]**2/w**2-F(w),0))]
    sol=solve_ivp(f,(w0,1),[beta*w0],rtol=1e-11,atol=1e-13,dense_output=True)
    x,D,wt=chebD(nt,-np.pi/2,np.pi/2); w=np.tan(x/2); z=np.sign(w)*np.array([sol.sol(max(abs(q),w0))[0]*(1 if abs(q)>=w0 else abs(q)/w0) for q in w])
    disc=(m*sol.y[0][-1])**2-F(1.)
    # C ~ A rho^2 at the axis: W=v^{2j}-u^{2j}~2j v^{2j-1}(v-u), rho=(v-u)/2 ; fix constant
    e=1e-6; cn=(A(1-e,1+e)*e*e)/(S(1-e,1+e)**(-2*a)*((1+e)**(2*j)-(1-e)**(2*j))**2)
    C=lambda u,v:cn*S(u,v)**(-2*a)*(v**(2*j)-u**(2*j))**2
    return dict(j=j,k=k,c=c,m=m,A=A,B=B,C=C,chi=x,D=D,zeta=z,w=w,disc=disc)
def theta(G,sig):
    """section: eta=exp(k*sig) scale"""
    x,D=G['chi'],G['D']; et=np.exp(G['k']*sig); r=et*np.cos(x); u,v=et-r,et+r; s0=np.log(v); z=G['zeta']*v**G['m']
    P=np.stack([u,v,z],1); e=D@P; A,B,C=G['A'],G['B'],G['C']; h=1e-6
    g=lambda u,v:np.stack([A(u,v),B(u,v),np.log(C(u,v))],1)
    du=(g(u+h*v,v)-g(u-h*v,v))/(2*h*v)[:,None]; dv=(g(u,v+h*v)-g(u,v-h*v))/(2*h*v)[:,None]; a,b=A(u,v),B(u,v)
    E=-a*e[:,0]*e[:,1]+b*e[:,2]**2
    low=np.stack([-a*e[:,1]/2,-a*e[:,0]/2,b*e[:,2]],1); dl=D@low
    # normal 1-forms: dZ-dz (null) ; normals X as vectors orthogonal to e in the 3-space: null directions
    # basis: n1=generator (null), find other null normal L=n2: solve g(L,e)=0,g(L,L)=0
    zc=G['zeta']; m=G['m']; ww=G['w']
    t0=np.where(np.abs(ww)>1e-9,ww,1e-9); 
    Fw=G['A'](ww**2,1.+0*ww)/G['B'](ww**2,1.+0*ww); zw=m*np.abs(zc)/np.maximum(np.abs(ww),1e-9)-np.sqrt(np.maximum(m*m*zc**2/np.maximum(ww**2,1e-18)-Fw,0))
    # generator covector p=(Zu,Zv,-1)*sign; use quadratic: normal plane spanned by q1,q2
    out=[]
    n=len(x); th=np.full(n,np.nan); thi=np.full(n,np.nan)
    for i in range(1,n-1):
        M=np.array([[0,-a[i]/2,0],[-a[i]/2,0,0],[0,0,b[i]]]); l=M@e[i]; U,s,Vt=np.linalg.svd(l[None]); q1,q2=Vt[1],Vt[2]
        q=np.array([[q1@M@q1,q1@M@q2],[q1@M@q2,q2@M@q2]]); 
        lam,vec=np.linalg.eigh(q); nT=vec[:,0]/np.sqrt(-lam[0]); nS=vec[:,1]/np.sqrt(lam[1]); T=nT[0]*q1+nT[1]*q2; X=nS[0]*q1+nS[1]*q2
        if T[0]+T[1]>0: T=-T                                   # future: eta decreasing
        rad=np.array([(-1)*1.,1.,0])                           # outward: d_rho ~ (-1,1,0), plus z
        ow=np.cos(x[i])*(X[1]-X[0])/2/v[i]+np.sin(x[i])*X[2]/abs(z).max(); X=X*np.sign(ow)
        def ex(V): return .5*(V[0]*du[i,2]+V[1]*dv[i,2])-(1/E[i])*(V@dl[i]-.5*(V[0]*(-du[i,0]*e[i,0]*e[i,1]+du[i,1]*e[i,2]**2)+V[1]*(-dv[i,0]*e[i,0]*e[i,1]+dv[i,1]*e[i,2]**2)))
        th[i],thi[i]=ex(T+X),ex(T-X)
    return th[1:-1],thi[1:-1],E.min()
def optimise(G,K=6,ps=(3,10,30,100)):
    x=G['chi']; M=np.stack([np.cos(x)**(2*k) for k in range(1,K+1)],1); Q=np.linalg.qr(M)[0]
    def obj(q,p):
        t,ti,E=theta(G,Q@q)
        if not np.isfinite(t).all() or E<=0: return 1e3+q@q
        e=-p*t; return (np.log(np.mean(np.exp(e-e.max())))+e.max())/p
    b=None
    for s0 in (0,-1,-2,-3):
        q=Q.T@(s0*np.cos(x)**2)
        for p in ps: q=minimize(obj,q,args=(p,),method='BFGS',options=dict(maxiter=60)).x
        t,ti,E=theta(G,Q@q)
        if np.isfinite(t).all() and (b is None or t.min()>b[0]): b=(t.min(),np.linalg.lstsq(M,Q@q,rcond=None)[0])
    return b
if __name__=='__main__':
    for j in (1,2,3):
        G=setup(j,31); m,q=optimise(G); r=[]
        for nt in (31,41,61): G=setup(j,nt); x=G['chi']; t,ti,E=theta(G,sum(c*np.cos(x)**(2*k+2) for k,c in enumerate(q))); r.append((nt,round(float(t.min()),4),round(float(t.max()),4),round(float(ti.max()),4),round(float(E),3)))
        print('g',j,'max-min',r,'q',np.round(q,3),flush=True)
