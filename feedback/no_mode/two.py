"""(1) spectral parts of q_h(t0) at 8 phases; (2) model of Proposition 2 built from the true q_h, dzeta_h, a, zeta; (3) Proposition 1: smooth psi with the response of h up to T1 and response 0 after T2;
(4) linear programs for cones. usage two.py NAME m [ne k]"""
import sys,resource; from lib import *; from scipy.optimize import linprog
nm,m=sys.argv[1],int(sys.argv[2]); b=load(nm,m,tuple(map(int,sys.argv[3:]))); H,ts,a,ze,q,z,E,hs,sg,nx,x=(b[k] for k in('H','ts','a','ze','q','z','E','hs','sg','nx','x')); dt=H/m; s=b['s']; kap=b['kap']
print('==',nm,'nx',nx,'m',m)
qh=np.einsum('ij,ij->i',q,hs); zh=np.einsum('ij,ij->i',z,hs)
# (1)
if nm!='K13':
    print('(1) phase: q_h = growing physical + shift + phase mode + rest ; f, a-zeta^2')
    for k in range(0,m,m//8):
        M=np.eye(nx)
        for i in range(m): M=E[(k+i)%m]@M
        w,V=np.linalg.eig(sg*M); c=np.linalg.solve(V,hs[k].astype(complex)); p=(q[k]@V)*c; r=np.log(abs(w)+1e-300)/H
        sh=np.argmin(abs(w-np.exp((1-kap)*H))); ph=np.argmin(abs(w-1)); gr=(r>.02)&(np.arange(nx)!=sh)&(np.arange(nx)!=ph); gr&=~((nm[:2]=='s1')&(abs(w.imag)>1e-6)); rest=~gr; rest[[sh,ph]]=False
        print('   %.3f: %.4f = %+.4f %+.4f %+.4f %+.4f ; %+.3f %+.3f'%(k/m,qh[k],p[gr].sum().real,p[sh].real,p[ph].real,p[rest].sum().real,b['f'][k],a[k]-ze[k]**2))
# (2)
if nm!='K13':
    nu=.5; per=2 if sg<0 else 1; T=np.arange(per*m+1)*dt; ext=lambda v,odd: np.r_[v[:-1],(-1. if odd else 1.)*v] if per==2 else v
    A,Z,B,DZ=ext(a,0),ext(ze,1),ext(qh,0),ext(zh,1); C=(1+kap+nu)/kap; g=1+A+nu-C*Z**2; cum=lambda v:np.r_[0,np.cumsum((v[1:]+v[:-1])/2)*dt]; R=np.exp(cum(g)); ph=cum(Z); k_=C*Z-2*DZ/B; e=np.c_[np.cos(ph),np.sin(ph)]; ep_=np.c_[-np.sin(ph),np.cos(ph)]; P=R[:,None]*e; h=(B/R)[:,None]*(e+k_[:,None]*ep_)
    print('(2) model: periodicity defect of p %.1e, q(t0;t0)-q_h %.1e, d/dt at the diagonal minus true value %.1e, range of R [%.2e,%.2e]'%(abs(P[-1]-P[0]).max(),abs((P*h).sum(1)-B).max(),abs(((np.gradient(P,T,axis=0,edge_order=2)-nu*P)*h).sum(1)-((1+A)*B-2*Z*DZ))[2:-2].max(),R.min(),R.max()))
# (3)
n=3*m; Q=[]; M=np.eye(nx); S=[]
for i in range(n+1): Q.append(sg**(i//m)*(q[i%m]@M)); M=E[i%m]@M
Q=np.array(Q); T1,T2=m//2,m; psi0=hs[0]-hs[0,0]; tgt=np.r_[Q[:T1+1]@psi0,np.zeros(n+1-T2)]; rows=np.vstack([Q[:T1+1],Q[T2:]]); scl=1/np.maximum(1,np.linalg.norm(rows,axis=1)); y=np.linalg.lstsq(rows*scl[:,None],tgt*scl,rcond=1e-13)[0]
resp=Q@y; full=Q@psi0; print('(3) max |q_psi-q_h| on [0,H/2] %.1e (q_h there <= %.2f); max |q_psi| on [H,3H] %.1e, against %.2e for psi=h; |psi|_max %.2e'%(abs(resp[:T1+1]-full[:T1+1]).max(),full[:T1+1].max(),abs(resp[T2:]).max(),abs(full[T2:]).max(),abs(y-y[0]).max()))
# (4) cones: psi = sum_{j=1..12} c_j (T_j(2x-1)-T_j(-1)), |c_j|<=1/j^2
ep=1e-30; I=np.eye(nx); J=(x<=1+1e-12)&(x>.02); xc=np.minimum(x,1.1); Cb=np.polynomial.chebyshev; nd=12; W=np.array([Cb.chebval(2*xc-1,np.eye(nd+1)[j])-(-1)**j for j in range(1,nd+1)]).T; bnd=[(-1/j**2,1/j**2) for j in range(1,nd+1)]; res=[]; bad=0
def lp(c,A,Ae=None):
    global bad; r=linprog(c,A_ub=A,b_ub=np.zeros(len(A)),A_eq=None if Ae is None else Ae[None],b_eq=None if Ae is None else [0],bounds=bnd,method='highs'); bad+=r.status!=0; return r.fun if r.status==0 else np.nan
for k in range(0,m,m//8):
    th,G,B=s.fields(hs[k][None]+1j*ep*I); A1=((G/B).imag/ep/(G/B).real).T[J]@W; A1/=np.linalg.norm(A1,axis=1)[:,None]      # rows: d log(1+a)(x)
    v0=-lp(-np.sign(ze[k])*(z[k]@W),-A1,q[k]@W); w0=-lp(-np.sign(ze[k])*(z[k]@W),-A1); best=(0,0); M=I.copy()
    for i in range(m+1):
        if i and i%(m//20)==0:
            Qr=sg**((k+i)//m)*(q[(k+i)%m]@M@W); v=lp(Qr,-A1)/(-lp(-Qr,-A1)); best=min(best,(v,i*dt))
        M=E[(k+i)%m]@M
    res.append((k/m,v0/w0,best[0],best[1]))
print('(4) programs without solution: %d. phase: (max |zeta| dzeta on the face da(1)=0)/(max on the cone); min/max of the later response over the cone {da(x)>=0 for all x}, time of the minimum'%bad); print('   '+' '.join('%.2f: %.2f, %.2f at %.2f;'%v for v in res))
print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
