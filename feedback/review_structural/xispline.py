"""Claims 2,3,4: instantaneous form with another discretization: 6-point stencils on a uniform grid in xi=-log(1-x), cubic B-splines in xi, complex-step derivative of inequality/sim.py."""
from rs import *; sys.path.insert(0,H+'/../inequality')
from sim import Grid,EPS; from scipy.interpolate import BSpline; from scipy.optimize import minimize_scalar
def spl(k2,X,d,step,quot=True,cs=(.3,.5,.55,.7,.9)):
    o,h0,_,_=css(k2,96); G=Grid(X,d); xi=G.xi; h=o.ev(h0,G.x); w=G.D@h; k=np.r_[0,0,0,np.arange(0,X-3,step)]; k=np.r_[k,[k[-1]]*3]; n=len(k)-4
    V=np.nan_to_num(BSpline.design_matrix(np.clip(xi,0,k[-1]-1e-9),k,3).toarray()); V[xi>=k[-1]]=0; V=V[:,:-3]
    u=G.D@o.ev(hu_(o,h0),G.x); sw=np.sqrt(omega(G.x)*d)[:,None]; keep=(xi<X-2)[:,None]; f=lambda A:keep*sw*A; q=f(u[:,None]); q/=np.linalg.norm(q)
    pr=(lambda A:A-q@(q.T@A)) if quot else (lambda A:A)
    lin_=lambda c:G.D@(G.rhs(h+1j*EPS*c)[0].imag/EPS); LV=np.array([lin_(G.cum(v)) for v in V.T]).T
    A=pr(f(V)); LV=pr(f(LV)); U,s,Vt=np.linalg.svd(A,full_matrices=False); g=s>1e-6*s[0]; Q=U[:,g]; Lm=Q.T@(LV@Vt[g].T/s[g]); a=pr(f(w[:,None]))[:,0]; a/=np.linalg.norm(a); la=(a@(LV@Vt[g].T/s[g])); a=Q.T@a; I=np.eye(len(a)); r=[]
    for c in cs:
        q0=np.outer(a,a)-c*c*I; qd=np.outer(a,la)-c*c*Lm; qd=qd+qd.T; z=minimize_scalar(lambda s:-np.linalg.eigvalsh(qd-2*s*q0)[0],bounds=(-5,10),method='bounded',options=dict(xatol=1e-6)); r.append('%.2f: %+.4f (s %.3f)'%(c,-z.fun,z.x))
    return len(a),r
if __name__=='__main__':
    for k2 in KS[:6]:
        for X,d,st in ((14,.02,.5),(18,.02,.35),(18,.01,.25)): print('k2 %.5f X %d d %.2f knots %.2f dim %d'%(k2,X,d,st,(z:=spl(k2,X,d,st))[0]),z[1],flush=True)
    print('control, no quotient',spl(1/3,18,.02,.35,False))
