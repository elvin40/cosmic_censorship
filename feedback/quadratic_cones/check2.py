"""Derivatives of N^(p) and l(p^) from prep() against finite differences along the flow; and the flow against E."""
import cone; from cone import *
def raw(b,s,kind,q,p):
    f=b.f(s); g=b.Q[1:]; w=weight(b,f,q)[0]; E=f['Vx'][1:]; p=p[1:]; c=(g*w*p*E).sum()/(g*w*E*E).sum(); p=p-c*E; return (g*w*p*p).sum(),(g*lam(b,f,kind,w)*p).sum()
for nm,kind,q in (('1','amp',(1,1,1,1,0)),('2','amp',(1.5,1.5,1,2,0)),('3','m:1',(1,.5,1,0,0)),('3','b',(1,.5,1,0,0)),('2','m:3',(1,1,1,1,0))):
    b=Bg(nm); 
    for i0 in (17,71):
        n=b.n; s=i0/n; f=b.f(s); L=b.Lp(f); x=b.x; e=2e-4
        for p in (np.cos(2*x),x*np.exp(-3*x)):
            Lp=L@p; L2=(b.Lp(b.f(s+1e-3))-b.Lp(b.f(s-1e-3)))/(2e-3*b.H)@p+L@Lp; pp,pm=(p+k*e*b.H*Lp+(e*b.H)**2/2*L2 for k in (1,-1)); a,c=raw(b,s+e,kind,q,pp),raw(b,s-e,kind,q,pm); fd=[(u-v)/(2*e*b.H) for u,v in zip(a,c)]
            # same quantities from the matrices
            keep=cone.np.linalg.eigh; st={}
            def spy(A): st['A']=A.copy(); r=keep(A); st['U']=r[1]; return r
            cone.np.linalg.eigh=spy; old=b.f; b1=b
            class One: pass
            P=None
            import types
            # call prep on a two-step subset by shifting the background
            bb=One(); bb.__dict__.update(b.__dict__); bb.f=lambda t:b.f(t+s) if t+s<1 else b.f(t+s-1); bb.sg=1.; bb.n=n; 
            try: P,dt=prep(bb,kind,q,n=1)
            finally: cone.np.linalg.eigh=keep
            w=weight(b,f,q)[0]; g=b.Q[1:]; r=np.sqrt(g*w); ez=r*f['Vx'][1:]; ez/=np.linalg.norm(ez); z=r*p[1:]; z=z-(z@ez)*ez; U=st['U']; nl=1.
            N,l=raw(b,s,kind,q,p); La,u,d,_=P[0]; y=U.T@z; ln=l/(u@y); print(nm,kind,i0,'dN: fd %.6g form %.6g | dl: fd %.6g form %.6g'%(fd[0],2*(La*y*y)[1:].sum(),fd[1],ln*(d@y)),flush=True)
