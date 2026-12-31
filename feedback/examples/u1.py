"""NEIGHBORING MODEL: two real massless scalar fields (one complex field F, flat target), Ric=2 Re(dF dF*). Solutions F=e^{i w t}f(x): both components periodic, P=2pi/w, metric self-similar.
Unknown H=f+... complex h profile (h=(rF)_r) on [0,1], polynomial, so smooth at C. i w H = L-form of dss.rhs with b^2 -> |b|^2. Mode count: eigenvalues of the linearization in the rotating frame."""
from dss import *; import json,sys,os
class U1:
    def __init__(s,nx,N=2.): s.o=X(nx,N); s.nx=nx
    def f(s,H,jac=False):                    # H (2,nx) real,imag
        o=s.o;N=o.N;x=o.x; b=H@o.B1.T; g=np.exp(o.J@(x*(b*b).sum(0))); gb=o.Am@g; hx=H@o.D.T; g1=gb[-1]; S=(N-1)*x*(o.B2@g)+(N/2-1)*gb; F=(gb/g1-x)*hx+S*b/g1
        if not jac: return F
        L=np.zeros((2,s.nx,2,s.nx))
        for j in range(2):
            dg=g[:,None]*(o.J@((2*x*b[j])[:,None]*o.B1)); dgb=o.Am@dg; d1=dgb[-1]/g1; dS=(N-1)*x[:,None]*(o.B2@dg)+(N/2-1)*dgb
            for i in range(2):
                L[i,:,j,:]=(hx[i]/g1)[:,None]*dgb-(gb/g1*hx[i]+S*b[i]/g1)[:,None]*d1+(b[i]/g1)[:,None]*dS
                if i==j: L[i,:,j,:]+=(gb/g1-x)[:,None]*o.D+(S/g1)[:,None]*o.B1
        return F,L.reshape(2*s.nx,2*s.nx),(1-gb/g).max(),(N-1)*(g[-1]/gb[-1]-1)
    def newton(s,H,w,it=80,tol=1e-11):
        n=s.nx; r0=None
        with np.errstate(all='ignore'):
            for i in range(it):
                F,L,mu,a=s.f(H,True); iH=np.stack([-H[1],H[0]]); R=np.r_[(w*iH-F).ravel()]; r=np.abs(R).max()
                if not np.isfinite(r): return None
                if r<tol: return H,w,mu,a,r
                J=np.zeros((2*n+1,2*n+1)); J[:2*n,:2*n]=-L; J[:n,n:2*n]-=w*np.eye(n); J[n:2*n,:n]+=w*np.eye(n); J[:2*n,2*n]=iH.ravel(); J[2*n,:2*n]=iH.ravel()
                try: d=-np.linalg.solve(J,np.r_[R,0])
                except np.linalg.LinAlgError: return None
                al=min(1,np.ptp(H)/np.abs(d[:-1]).max(),.5*abs(w)/abs(d[-1])); q=np.linalg.norm(R)
                for _ in range(12):
                    H2=H+al*d[:-1].reshape(2,n); w2=w+al*d[-1]; F2=s.f(H2); 
                    if np.linalg.norm(w2*np.stack([-H2[1],H2[0]])-F2)<(1-.1*al)*q: break
                    al/=2
                else: return None
                H,w=H2,w2
                if np.ptp(H)<1e-3 or w<.02: return None
    def modes(s,H,w):
        n=s.nx; _,L,mu,a=s.f(H,True); M=L.copy(); M[:n,n:]+=w*np.eye(n); M[n:,:n]-=w*np.eye(n); e=np.linalg.eigvals(M); return e[np.argsort(-e.real)],a
def refine(H,w,n0,n1,N=2.):
    p,q=U1(n0,N),U1(n1,N); return q,q.newton(H@p.o.ev(q.o.x).T,w)
if __name__=='__main__':
    os.makedirs('data',exist_ok=True); found={}; cnt={}; nx=int(sys.argv[1]); p=U1(nx); r=np.random.default_rng(1); nt=0; x=p.o.x
    for s in range(6000):
        k=r.integers(1,5); c=r.normal(size=(2,k+1))*r.choice([.3,1,3]); H=c@np.stack([np.cos(np.pi*j*x) for j in range(k+1)]); w=np.exp(r.uniform(np.log(.2),np.log(12))); q=p.newton(H,w); nt+=1
        if q is None: continue
        key=(round(q[1],3)); cnt[key]=cnt.get(key,0)+1
        if key not in found: found[key]=q
    print('guesses',nt,'distinct raw hits',len(found)); 
    for key in sorted(found):
        H,w=found[key][:2]; ok=True; row=[]
        for a,b in ((nx,56),(56,72)):
            q,z=refine(H,w,a,b)
            if z is None: ok=False; break
            H,w=z[:2]; row.append(w)
        if not ok or abs(row[0]-row[1])>1e-4*row[1]: print('omega',key,'hits',cnt[key],'NOT confirmed',row); continue
        e,a=q.modes(H,w); np.savez('sol/u1_w%.4f.npz'%w,H=H,w=w,nx=64); o=dict(omega=w,P=2*np.pi/w,a=a,mu=z[2],hits=cnt[key],F=z[4],modes=[str(np.round(v,4)) for v in e[:10]],spec_tail=float(np.abs(H@q.o.Vi.T)[:,-3:].max())); print(json.dumps(o),flush=True)
