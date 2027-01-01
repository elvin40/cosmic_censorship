"""Overlap test. For each phase, in L^2(w dx) modulo V_x: angle of h_x to the leading mode v and to the Riesz vector of the leading left functional beta; window (sin^2(u,beta), cos^2(u,v)) for c^2, which is NECESSARY for invariance
(v in the cone, beta without zero on the cone), against the window of c^2 found by the invariance test. Other vectors: exact solution of rate 0 (d_x(x h_x) modulo V_x), profile (1+X)^-2.
usage: angles.py NAME N [a0 a1 g be]"""
from flow import *; from scipy.interpolate import BSpline
nm,N=sys.argv[1],int(sys.argv[2]); q=tuple(float(v) for v in sys.argv[3:7]) or (2.,-2.,1.,1.); b=Flow(nm,N); z=np.load(D+'/data/%s_%d.npz'%(nm,N)); SS,ph=z['S'],z['ph']; K=len(ph); H=b.H
def weight(f,q):
    x=f['x']; X=x/f['rc']/q[2]; w=np.zeros(b.N); w[1:]=x[1:]**q[1]*(X[1:]**2/(1+X[1:]**2))**((q[0]-q[1])/2)*(1-x[1:])**q[3]; return w
def frame(f,q): 
    om=(b.C[-1]*f['xs'])*weight(f,q); r=np.sqrt(np.maximum(om,0)); e=r*f['Vx']; e/=np.linalg.norm(e); return r,e
def basis(m):
    t=np.r_[[0]*3,np.linspace(0,1,m-2),[1]*3]; return np.nan_to_num(BSpline(t,np.eye(m),3)(np.minimum(b.s,1-1e-13)))
def halfmap(k):
    P=np.eye(b.N)
    for j in range(K): P=SS[(k+j)%K]@P
    return P
def compress(P,r,e,Bs,cut=1e-7):
    pr=lambda Y:Y-np.outer(e,e@Y); Z=pr(r[:,None]*Bs); U,s,Vt=np.linalg.svd(Z,full_matrices=False); k=s>cut*s[0]; T=Vt[k].T/s[k]; return U[:,k],pr(r[:,None]*(P@(Bs@T)))
def invar(U,S1,u,c2,mus):
    """best (min over p of [Q(Sp)-mu Q(p)]/(mu c2 |p|^2)) and the interval of log mu with positive value; direct eigenvalues"""
    A=S1.T@u; B=U.T@u; G=S1.T@S1; n=len(B); o=[np.linalg.eigvalsh((np.outer(A,A)-c2*G)/m-np.outer(B,B)+c2*np.eye(n))[0]/c2 for m in mus]; return np.array(o)
if __name__=='__main__':
    m=min(120,N//4); Bs=basis(m); C2=np.exp(np.linspace(-6.5,-.02,70)); tau0=b.smin
    for k in range(K):
        f=b.bg(ph[k]); r,e=frame(f,q); P=halfmap(k); U,S1=compress(P,r,e,Bs); M=U.T@S1; ev,R=np.linalg.eig(M); o=np.argsort(-abs(ev)); lam=np.log(abs(ev[o[:3]]))/H; v=R[:,o[0]].real; v/=np.linalg.norm(v); l,Lf=np.linalg.eig(M.T); be=Lf[:,np.argmax(abs(l))].real; be/=np.linalg.norm(be)
        nr=lambda c:(lambda y:y/np.linalg.norm(y))((lambda y:y-e*(e@y))(r*c)); u=nr(f['hx']); uv=(u@(U@v))**2; ub=(u@(U@be))**2; X=f['x']/f['rc']; e2=(u@nr(f['Sx']))**2; g=nr((1+X)**-2); gv=(g@(U@v))**2; gb=(g@(U@be))**2
        z1=abs(ev[o[0]]); A=S1.T@u; Bv=U.T@u; G=S1.T@S1; ok=[]
        mus=np.exp(2*H*np.linspace(lam[1].real,lam[0],24)[1:-1])
        for c2 in C2:
            if not (1-ub<c2*1.3 and c2<uv*1.3): ok.append(False); continue
            ok.append(bool((invar(U,S1,u,c2,mus)>0).any()))
        ok=np.array(ok); J=weight(f,q)*f['hx']**2*f['xs']; J=b.C@J; med=np.interp(.5*J[-1],J,X); ta=((ph[k]-tau0+.5)%1-.5)*H; dE=S1.T@S1
        Eerr=np.linalg.norm((r*(P@f['Vx']))-e*(e@(r*(P@f['Vx']))))/np.linalg.norm(r*(P@f['Vx']))
        print('%s tau %+5.2f zeros/rho_c %-12s | rates %s | ang(h_x,mode) %4.1f ang(h_x,left) %4.1f sum %5.1f | necessary c2 in (%.3f,%.3f) found [%.3f,%.3f] | cos2(h_x,rate-0 solution) %.3f | (1+X)^-2: %4.1f %4.1f | ang(mode,left) %4.1f | median X of w h_x^2 %.2f | E defect %.0e'%(nm,ta,np.round(X[1:-1][(f['th'][1:-1]*f['th'][2:]<0)][-2:],1),np.round(lam,3),*np.degrees(np.arccos(np.sqrt([uv,ub]))),np.degrees(np.arccos(np.sqrt([uv,ub]))).sum(),1-ub,uv,C2[ok].min() if ok.any() else np.nan,C2[ok].max() if ok.any() else np.nan,e2,*np.degrees(np.arccos(np.sqrt([gv,gb]))),np.degrees(np.arccos(abs(v@be))),med,Eerr),flush=True)
