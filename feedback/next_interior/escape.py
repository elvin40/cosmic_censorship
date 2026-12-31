"""NUMERICAL. Vector field escape function for null geodesics of solution 1 (NEXT_INTERIOR.md 5.3).
Null coordinates u=T-X, v=T+X, metric conformal to -dT^2+dX^2+R^2 dsigma^2. l = A p_u + B p_v, A=aT-aX, B=aT+aX, aT=|T|^n sum cos/sin(m tau) xi^(2k), aX odd in xi.
On p_u p_v = L^2/(4R^2), p_u=(L/2R)e^w, p_v=(L/2R)e^-w, along the flow with s=-log|T|: need l>0 and dl/ds <= -g l. LP: maximize g by bisection for given n.
Every w is sampled (compactified), also w=+-inf. Run: ../rigor/.venv/bin/python escape.py"""
import os,sys
os.environ['OMP_NUM_THREADS']='1'; sys.dont_write_bytecode=True; sys.path.insert(0,'../rigor')
import numpy as np
from scipy.optimize import linprog
from rt import load_refa
mu,C=load_refa('../rigor/ref/RefA.dat'); M,N=C[1].shape; W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2))
def ev(c,t,x): return ((np.exp(.5j*np.outer(t,np.arange(M)))@(c*W))*np.cos(np.outer(np.arange(N),np.arccos(x))).T).sum(1).real
def lg(t,x): return -np.log(mu+x*(ev(C[0],t,x)-ev(C[1],t,x)+ev(C[1],t,-x))/2)          # log(R/X)+const
def build(n,nt,xs,ws,Kt,Kx,flat=False):
    t,x=[a.ravel() for a in np.meshgrid(2*np.pi*np.arange(nt)/nt,xs,indexing='ij')]; h=1e-4
    gt=(lg(t+h,x)-lg(t-h,x))/2/h; gx=(lg(t,np.minimum(x+h,1))-lg(t,x-h))/(np.minimum(x+h,1)-x+h)
    if flat: gt,gx=0*t,0*x
    # |T|=1 at the point: tau=-log|T|/mu, xi=X/|T|: d_T(tau)=1/mu, d_T(xi)=xi, d_X(xi)=1
    RT=gt/mu+x*gx; RX=1/x+gx                                                             # d log R
    cols=[]
    for m in range(-Kt,Kt+1):
        c,dc=(np.cos(m*t),-m*np.sin(m*t)) if m>=0 else (np.sin(-m*t),-m*np.cos(m*t))
        for k in range(2*Kx+2):
            f=x**k*c; fX=k*x**max(k-1,0)*c if k else 0*x; fT=-n*f+dc*x**k/mu+x*fX          # d_T|T|^n=-n at |T|=1
            cols.append((k%2,f,fT,fX))
    P=[];Q=[]
    for w in ws:                                                                        # weights: e^w,e^-w scaled
        ew,em=(w,1/w)
        s=1/(ew+em)
        lp=[];dl=[]
        for odd,f,fT,fX in cols:
            aT,aX=(0,1) if odd else (1,0)
            A,B=(aT-aX)*f,(aT+aX)*f; d=lambda e,q:(aT+e*aX)*q
            Au,Av=d(-1,fT-fX)/2,d(-1,fT+fX)/2; Bu,Bv=d(1,fT-fX)/2,d(1,fT+fX)/2
            Ru,Rv=(RT-RX)/2,(RT+RX)/2
            # H=p_u p_v-L^2/4R^2: u'=p_v, v'=p_u, p_u'=-(L^2/2R^2) R_u/R. with a=L/2R: l/a=A w+B/w ; l'/a^2 = Au+Av w^2+Bu/w^2+Bv-2A Ru-2B Rv ; T'=(p_u+p_v)/2=a(w+1/w)/2, s=-log|T|, ds=T'
            lp.append((A*ew+B*em)*s); dl.append((Au+Av*ew**2+Bu*em**2+Bv-2*A*Ru-2*B*Rv)*2*s*s)
        P.append(np.array(lp).T);Q.append(np.array(dl).T)
    return np.concatenate(P),np.concatenate(Q)
def best(P,Q,it=9,lo=-1.,hi=1.):
    sol=None
    for _ in range(it):
        g=(lo+hi)/2; r=linprog(np.zeros(P.shape[1]),A_ub=np.concatenate([-P,Q+g*P,P[:1]*0+P.mean(0)]),b_ub=np.concatenate([-np.ones(len(P))*.02,np.zeros(len(Q)),[1.]]),bounds=(-200,200),method='highs')
        if r.status==0: lo,sol=g,r.x
        else: hi=g
    return lo,sol
if __name__=='__main__':
    ws=np.tan(np.linspace(.0,1,15)*np.pi/2*.998+.0015); xs=np.concatenate([np.linspace(.03,.97,16),[.99,1-1e-9]])
    for flat in (True,False):
        for n in (.5,.8,.9,1.):
            for Kt,Kx in ((2,2),(4,4)):
                P,Q=build(n,24,xs,ws,0 if flat else Kt,Kx,flat); g,_=best(P,Q); print('flat' if flat else 'solution 1','n',n,'modes',Kt,Kx,'best g %.3f'%g,flush=True)
