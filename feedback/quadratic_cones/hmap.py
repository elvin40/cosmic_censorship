"""Half-period form of the cone condition, modulo E=V_x: is there gamma, mu with Q(Sp)-mu Q(p)>0 for all p, Q=l^2/|l|^2-gamma*N, at the phase t0?
Data p = m smooth splines in asinh(x/eps); images are not projected; norms by quadrature. Rough data: factor of the transport along rays, bounded by exp int sup_x j.
Printed: rates of S modulo E; for each candidate the largest width W=log(mu+/mu-)/2 of the interval of mu (needed >0), the lower rate bound log(mu+)/(2H), and the cosine of l with the exact left vector.
usage: hmap.py name m nphases"""
from cone import *; from scipy.linalg import expm; from scipy.interpolate import BSpline; import warnings; warnings.filterwarnings('ignore')
CAND=[('amp',(a0,a1,g,be,0)) for a0 in (1,2) for a1 in (0,-1,-2) for g in (1,2) for be in (0,1)]+[('LEFT',(1,-1,1,0,0)),('LEFT',(2,-1,1,0,0))] if os.environ.get('SCAN') else [('amp',(1,1,1,1,0)),('amp',(1,0,1,1,0)),('amp',(1,0,1,0,0)),('amp',(1,-1,1,0,0)),('amp',(1.5,1.5,1,2,0)),('dth',(1,1,1,1,0)),('m:1',(1,0,1,1,0)),('m:3',(1,0,1,1,0)),('m:3',(1,-1,1,0,0)),('b',(1,0,1,1,0)),('b',(1,-1,1,0,0)),('LEFT',(1,1,1,1,0)),('LEFT',(1,0,1,0,0)),('LEFT',(1,-1,1,0,0))]
def segs(b,K):
    """propagators of p over K equal parts of the half period (fourth-order Magnus steps)"""
    out=[]; g3=np.sqrt(3)/6; n=b.n
    for k in range(K):
        P=np.eye(b.N)
        for i in range(k*n//K,(k+1)*n//K): A1,A2=(b.Lp(b.f((i+.5+c)/n)) for c in (-g3,g3)); P=expm(b.dt/2*(A1+A2)+np.sqrt(3)/12*b.dt**2*(A2@A1-A1@A2))@P
        out.append(P)
    return out
def splines(b,m,deg=3):
    e=b.rc.min()*2; s=np.arcsinh(b.x/e); s=s/s[-1]; t=np.r_[[0]*deg,np.linspace(0,1,m-deg+1),[1]*deg]; return np.nan_to_num(BSpline(t,np.eye(m),deg)(np.minimum(s,1-1e-13)))
def width(Mu,Sg,su,u,gs,lm):
    """Sg=S^T S, su=S^T u in orthonormal data coordinates; returns best (W,log mu+,gamma)"""
    s2,U=np.linalg.eigh(Sg); a=U.T@su; c=U.T@u; best=(-1.,0,0); lms=np.asarray(lm)
    for g in gs:
        ok=[]
        for l in lms:
            mu=np.exp(l); d=g*(1-s2/mu); a1=a/np.exp(l/2); neg=(d<0).sum()      # divided by mu
            if neg>1: ok.append(False); continue
            G=np.array([[1+(a1*a1/d).sum(),(a1*c/d).sum()],[(a1*c/d).sum(),-1+(c*c/d).sum()]]); ev=np.linalg.eigvalsh(G)      # C=diag(1,-1): D+WCW^T>0 iff In(C^-1+W^T D^-1 W)=(1,1) (neg=0) or (2,0) minus... Sylvester: In(-C^-1-G)=(1,1)-(neg moved)
            ok.append((neg==0 and ev[0]<0<ev[1]) or (neg==1 and ev[1]<0))
        ok=np.array(ok)
        if ok.any(): w=(lms[ok].max()-lms[ok].min())/2; best=max(best,(w,lms[ok].max()/2,g))
    return best
if __name__=='__main__':
    nm,m,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); b=Bg(nm); assert b.n%K==0; SG=segs(b,K); x=b.x; g=b.Q; Bs=splines(b,m); H=b.H
    for k in range(K):
        S=np.eye(b.N)
        for r in range(K): S=SG[(k+r)%K]@S
        f=b.f(k/K); E=f['Vx']; cache={}
        for kind,q in CAND:
            w=np.r_[0,weight(b,f,q)[0]]; r=np.sqrt(g*w); ez=r*E; ez/=np.linalg.norm(ez); pr=lambda Y:Y-np.outer(ez,ez@Y)
            Z=pr(r[:,None]*Bs); Uq,sv,Vt=np.linalg.svd(Z,full_matrices=False); keep=sv>1e-6*sv[0]; T=Vt[keep].T/sv[keep]; Q0=Uq[:,keep]; S1=pr(r[:,None]*(S@(Bs@T))); 
            C=Q0.T@S1; ev,VL=np.linalg.eig(C.T); o=np.argsort(-abs(ev)); left=Q0@VL[:,o[0]].real; left/=np.linalg.norm(left)
            if not cache: cache=1; print('%s phase %d/%d rates mod E'%(nm,k,K),np.round(np.log(abs(ev[o[:4]]))/H,3),'sign of the leading multiplier relative to the sign of h %+d'%np.sign(ev[o[0]].real*b.sg),flush=True)
            if kind=='LEFT': u=left
            else: lz=np.zeros(b.N); z=r>0; lz[1:]=np.where(z[1:],np.sqrt(g[1:]/np.where(w[1:]>0,w[1:],1))*lam(b,f,kind,w[1:]),0); lz=lz-(lz@ez)*ez; u=lz/np.linalg.norm(lz)
            lam1=2*np.log(abs(ev[o[0]])); W=width(None,S1.T@S1,S1.T@u,Q0.T@u,np.exp(np.linspace(-6,-.05,25)),np.linspace(0,lam1+1,160)); print('   %-5s %-22s W %6.2f  rate>= %.2f gamma %.3f cos(l,left) %.3f'%(kind,q,W[0],W[1]/H,W[2],abs(u@left)),flush=True)
