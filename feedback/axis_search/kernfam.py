"""Kernel of the linearised vacuum equations (all axisymmetric homothetic h, any z dependence) modulo gauge at exact g_eps, g_j.
Background: exact, adapted coordinates, degree 2 in Z and Nw in rho^2. h: rectangular polynomials Z^a (rho^2)^c, a<=nz, c<=nw."""
from adapt import *
import json,time,os
class RB(Basis):
    def __init__(b,nz,nw,twist=True):
        b.n=max(nz,nw); b.twist=twist; b.st=list(range(10 if twist else 7)); b.dof=[(k,a,c) for k in b.st for c in range(nw+1) for a in range(nz+1)]; b.N=len(b.dof)
def background(kind,p,al,ex,Nw=36,deg=5):
    f,ft=metric(kind,p,al,ex,deg); B=RB(2,Nw,True)
    w=(1-np.cos(np.pi*(np.arange(Nw+8)+.5)/(Nw+8)))/2; X,Z=[t.ravel() for t in np.meshgrid(np.sqrt(w),np.array([-.95,-.4,.1,.6,1.]))]; G=f(X,Z); y=np.stack([G[:,a,b] for a,b in PAIR],1).ravel()
    A=B.jets(X,Z).reshape(len(X),10,10,-1)[:,:,0].reshape(-1,B.N); sc=np.linalg.norm(A,axis=0); c=np.linalg.lstsq(A/sc,y,rcond=1e-14)[0]/sc
    return B,c,np.abs(A@c-y).max()/np.abs(y).max()
def kernel(B,c,nz,nw,twist=True,gz=4,gw=6,nr=None,nt=None,nev=8,vec=False):
    H=RB(nz,nw,twist); x,z,w=nodes(nr or nw+gw+3,nt or nw+gw+nz//2+5); keep=z>-2; U=np.concatenate([B.jets(x[i:i+100],z[i:i+100])@c for i in range(0,len(x),100)])
    R,D,_=linearize(U); P=len(x); rows=list(range(10)) if twist else TF
    A=np.zeros((P,len(rows),H.N)); Hm=np.zeros((P,10,H.N)); sc=np.array([1 if a==b else 2**.5 for a,b in PAIR])
    for i in range(0,P,60):
        J=H.jets(x[i:i+60],z[i:i+60]); A[i:i+60]=np.einsum('pak,pkj->paj',D[i:i+60][:,rows],J); Hm[i:i+60]=J.reshape(len(J),10,10,-1)[:,:,0]*sc[None,:,None]
    A=(A*w[:,None,None]).reshape(-1,H.N); Hm=(Hm*w[:,None,None]).reshape(-1,H.N)
    g=np.zeros((P,4,4)); d=np.zeros((P,4,4,4)); h=np.zeros((4,4,4,4))
    for q in range(P): unpack(U[q],g[q],d[q],h)
    mz,mw=nz+gz,nw+gw; m=max(mz,mw); W=2*x*x-1; I=np.eye(m+1); T=lambda v,k:np.array([C.chebval(v,C.chebder(I[i],k) if k else I[i]) for i in range(m+1)]); Tz,Tz1,Tw,Tw1=T(z,0),T(z,1),T(W,0),2*T(W,1); cols=[]
    for comp in ((0,1,3,2) if twist else (0,1,3)):
        for b in range(mw+1):
            for a in range(mz+1):
                f=Tz[a]*Tw[b]; fz=Tz1[a]*Tw[b]; fx=2*x*Tz[a]*Tw1[b]; V=np.zeros((P,4)); dV=np.zeros((P,4,4))
                if comp in (0,3): V[:,comp]=f; dV[:,1,comp]=fx; dV[:,3,comp]=fz
                elif comp==1: V[:,1]=x*f; dV[:,1,1]=f+x*fx; dV[:,3,1]=x*fz; dV[:,2,2]=f
                else: V[:,2]=x*f; dV[:,1,2]=f+x*fx; dV[:,3,2]=x*fz; dV[:,2,1]=-f
                L=np.einsum('pc,pcab->pab',V,d); q=np.einsum('pbc,pca->pab',dV,g); L+=q+np.swapaxes(q,1,2)
                cols.append((np.stack([L[:,i,j] for i,j in PAIR],1)*sc*w[:,None]).ravel())
    G=np.array(cols).T; G/=np.linalg.norm(G,axis=0); Q,s,_=np.linalg.svd(G,full_matrices=False); Q=Q[:,s>1e-11*s[0]]
    H2=Hm-Q@(Q.T@Hm); M=np.vstack([A,H2]); _,s,vt=np.linalg.svd(np.linalg.qr(M,mode='r')); k=s>1e-8*s[0]; Bk=vt[k].T/s[k]
    u,ss,vv=np.linalg.svd(np.linalg.qr(A@Bk,mode='r')); ss=ss[::-1]; out=ss/np.sqrt(np.maximum(1-ss**2,1e-300))
    bg=float(np.sqrt((R**2*w[:,None]**2).sum()))
    return (out[:nev],int((~k).sum()),bg)+((H,Bk@vv[::-1].T[:,:nev]) if vec else ())
def pick(kind,p):
    r=[]
    for ex in (1.04,1.08):
        for al in (.05,.1,.2,.3,.45,.6,.8,1.,1.4,2.,3.):
            if al*ex**2/(1+al)>=.985: continue
            for deg in (3,6):
                try: B,c,e=background(kind,p,al,ex,deg=deg)
                except Exception: continue
                x,z,w=nodes(24,16); U=B.jets(x,z)@c; g=full(U); ev=np.linalg.eigvalsh(g)
                if not((ev[:,0]<0).all() and (ev[:,1]>0).all()): continue
                th=np.linspace(0,np.pi,121); bx,bz=np.sin(th),np.cos(th); gi=np.linalg.inv(full(B.jets(bx,bz)@c)); F=np.stack([0*bx,bx,0*bx,bz],1); q=np.einsum('pa,pab,pb->p',F,gi,F).max()
                R=np.sqrt(((ricci_all(U)*w[:,None])**2).sum())
                if q<-1e-3 and R<1e-4: r.append((np.linalg.cond(g).max(),al,ex,deg,float(q),float(R)))
    return sorted(r)
if __name__=='__main__':
    out='kernfam.jsonl'; done={(d['kind'],d['p'],d['nz'],d['nw']) for d in map(json.loads,open(out))} if os.path.exists(out) else set()
    job=[(a.split(':')[0],float(a.split(':')[1])) for a in sys.argv[2:]]; res=[tuple(map(int,r.split('x'))) for r in sys.argv[1].split(',')]
    for kind,p in job:
        p=int(p) if kind=='j' else p
        if all((kind,p,a,b) in done for a,b in res): continue
        r=pick(kind,p)
        if not r: print(kind,p,'no domain',flush=True); continue
        _,al,ex,deg,q,Rb=r[0]; B,c,e=background(kind,p,al,ex,deg=deg)
        for nz,nw in res:
            if (kind,p,nz,nw) in done: continue
            t=time.time(); qv,gd,bg=kernel(B,c,nz,nw,B.twist); d=dict(kind=kind,p=p,nz=nz,nw=nw,al=al,ex=ex,deg=deg,qbdry=q,bg=bg,gauge=gd,q=[float('%.3g'%v) for v in qv],t=round(time.time()-t))
            print(d,flush=True); open(out,'a').write(json.dumps(d)+'\n')
