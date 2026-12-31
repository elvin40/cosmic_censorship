"""Test 4 (final form). k-family: norm int omega w^2 dxi, axis w=h_xi. Smooth test space: cubic B-splines in xi on graded knots; no quotient. r=1/c^2."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=['.','../inequality','../../k_selfsimilar']
import numpy as np, scipy.linalg as sl
from sim import Grid,EPS; from t_kfam import bg
from axes import omega
from scipy.interpolate import BSpline
from scipy.optimize import minimize_scalar
def run(k2,d,step,X):
    G=Grid(X,d); h,B=bg(k2,G); xi=G.xi; w=G.D@h; k=np.r_[0,0,0,np.arange(0,6,step),np.linspace(6,X-8,int((X-8)/3))]; k=np.r_[k,[k[-1]]*3]; n=len(k)-4
    V=np.nan_to_num(BSpline.design_matrix(np.clip(xi,0,k[-1]-1e-9),k,3).toarray()); V[xi>=k[-1]]=0; V=V[:,:-3]    # compactly supported test functions G=dh_xi; the axis enters only through <w,G> and |w|^2 with its tail
    C=np.array([G.cum(v) for v in V.T]).T; LV=np.array([G.D@(G.rhs(h+1j*EPS*c)[0].imag/EPS) for c in C.T]).T
    W=(omega(G.x)*d)[:,None]; W[0]/=2; keep=xi<X-4; ip=lambda A,B_:(A[keep]*W[keep]).T@B_[keep]
    g=ip(V,V); e,U=np.linalg.eigh(g); q=e>1e-10*e.max(); Z=U[:,q]/np.sqrt(e[q]); a=Z.T@ip(V,w[:,None])[:,0]; ww=float(ip(w[:,None],w[:,None])[0,0])+w[keep][-1]**2/2/k2; a/=np.sqrt(ww); S=Z.T@ip(V,LV)@Z; I=np.eye(len(a)); out=[]
    for c in (.3,.4,.5,.6,.7,.8,.9,.95):
        Q=np.outer(a,a)-c*c*I; qd=Q@S; qd=qd+qd.T; f=lambda s:-np.linalg.eigvalsh(qd-2*s*Q)[0]; o=minimize_scalar(f,bounds=(0,8*k2),method='bounded',options=dict(xatol=1e-4*k2)); out.append((c,round(-o.fun/k2,2),round(o.x/k2,2)))
    print('limit k->0 of margin/k2, 2c^2(1-c^2):',[round(2*c*c*(1-c*c),2) for c in (.3,.4,.5,.6,.7,.8,.9,.95)]) if k2==.01 else 0; print('k2 %.3f grid %.3f knots %.2f dim %d'%(k2,d,step,len(a)),'2 int omega w^2 = %.3f'%(2*ww),'rate*/k2 of the compressed generator %.3f'%(np.linalg.eigvals(S).real.max()/k2),'| (c, margin/k2, s/k2):',out,flush=True)
if __name__=='__main__':
    for k2,X in ((.01,500),(.02,300),(.05,160),(.1,100),(.2,60),(.3,50)): run(k2,.05,.5,X)
    run(.05,.025,.25,160); run(.05,.05,1.,160)
