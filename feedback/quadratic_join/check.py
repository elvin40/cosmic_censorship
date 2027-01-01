"""(1) Identity d/dt sum b p^2/R = - sum_{ij} b_i K_ij R_j (rho_i-rho_j)^2 for the true operator, R a positive direct solution, b an exact adjoint solution, rho=p/R smooth; also conservation of b(p).
(2) cos^2 between the exact adjoint b and the formulas of the plateau (density x L; top eigenvector not used) and between v and R theta, in the weight of the moving cone. usage: check.py name"""
from moving import *
nm=sys.argv[1]; s=Hp(nm,96); b=s.b; x=b.x; H=s.R.H
for tau in (-.7*H,-.45*H,-2.,-1.):
    k=int(np.argmin(abs(s.tau-tau))); f=s.F[k]; t=s.R.t[k]; X=x/f['rc']; e=2e-3; r=X/(1+X)+.3*np.sin(np.log1p(X)); R0=(1+X)**-2.; p0=r*R0; A=b.Lp(f); B=s.B[k]
    def M(d): P=expm(d*A); q=np.linalg.solve(P.T,B); return q@((P@p0)**2/(P@R0)),q@(P@p0)
    lhs=(M(e)[0]-M(-e)[0])/(2*e); J=B[:,None]*f['K']*R0[None]; rhs=-(J*(r[:,None]-r[None])**2).sum()
    w=weight_e(b,f,'rv',B,dict(v=s.v[k])); F=Fw(b,f,w); ub=un(F.pr(np.where(F.r>0,B/np.where(F.r>0,F.r,1),0))); l=b.Q*plateauL(b,f); ul=un(F.pr(np.where(F.r>0,l/np.where(F.r>0,F.r,1),0))); uv=un(F.pr(F.r*s.v[k])); ur=un(F.pr(F.r*plateau(b,f)*f['th']))
    print('%s tau %.2f: d/dt by differences %.6e, double sum %.6e; b(p) conserved to %.1e | cos^2(b, x L) %.3f, cos^2(v, R theta) %.3f, cos^2(v,b) %.3f'%(nm,s.tau[k],lhs,rhs,abs(M(e)[1]/M(0)[1]-1),(ub@ul)**2,(uv@ur)**2,(ub@uv)**2),flush=True)
