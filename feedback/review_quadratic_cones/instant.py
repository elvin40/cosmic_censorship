"""Instant inequality (3.3), own form: in L^2(w) orthonormal coordinates on V_x^perp the form dQ/dt-2sQ is F0(gamma,s)-gamma' I. So the admissible set is gamma' <= max_s lambda_min F0(gamma,s) (concave in s). No Schur complement, no Sylvester count.
y=log gamma, y'=max_s lambda_min F0/gamma - delta, started at y=-0.02 and iterated to a periodic solution. usage: instant.py NAME N nt a0 a1 g be delta..."""
from flow import *; from scipy.optimize import minimize_scalar
nm,N,nt=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); q=tuple(float(v) for v in sys.argv[4:8]); dl=[float(v) for v in sys.argv[8:]]; b=Flow(nm,N,e1=.02); n1=slice(1,N-1)
def pieces(sig):
    f=b.bg(sig); x,B,a=(f[k][n1] for k in ('x','B','a')); X=x/f['rc']/q[2]; D0=(q[0]-q[1])/(1+X*X); w=x**q[1]*(X*X/(1+X*X))**((q[0]-q[1])/2)*(1-x)**q[3]; wt=-f['rcd']/f['rc']*D0; wx=(D0+q[1])/x-q[3]/(1-x)
    j=1.5*a*B/x-.5+.5*(wt-(B-x)*wx); r=np.sqrt(np.maximum((b.C[-1]*f['xs'])[n1]*w,1e-300)); Kf=b.K(f); K=Kf[n1,n1]*r[:,None]/r; A=(K+K.T)/2; A[np.arange(N-2),np.arange(N-2)]+=j; Z=f['hx']; S=(Kf@Z)[n1]-B/x**2*f['th'][n1]*((1+a)*f['th'][n1]**2-3*a); e=r*f['Vx'][n1]; e/=np.linalg.norm(e)
    Q=np.linalg.qr(np.c_[e,np.eye(N-2)[:,1:]])[0][:,1:]; A=Q.T@A@Q; z=Q.T@(r*Z[n1]); nz=np.linalg.norm(z); u=z/nz; s=Q.T@(r*S)/nz; Au=A@u; return A,u,2*Au-s-u*(u@Au)+u*(s@u),j,np.log(nz),u@Au-s@u      # d<u,p>/dt=<c,p>
def F0(P,g,s): A,u,c=P[:3]; M=np.outer(u,c); return M+M.T-2*g*A-2*s*np.outer(u,u)+2*s*g*np.eye(len(u))
def M(P,g):
    o=minimize_scalar(lambda s:-np.linalg.eigvalsh(F0(P,g,s))[0],bounds=(-15,15),method='bounded',options=dict(xatol=2e-3)); return -o.fun/g,o.x
T=[pieces(i/nt) for i in range(nt)]; dt=b.H/nt; L=np.array([p[4] for p in T]); dL=(np.roll(L,-1)-np.roll(L,1))/2/dt; print(nm,'N',N,'nt',nt,'weight',q,'check d log|Z|/dt = A_uu-<S,u>/|Z|: max defect %.1e of %.1f'%(abs(dL-[p[5] for p in T]).max(),abs(dL).max()),'| max top eigenvalue of A %.2f'%max(np.linalg.eigvalsh(p[0])[-1] for p in T[::4]),flush=True)
for d in dl:
    y=-.02; old=None; df=None; st='open'
    for per in range(14):
        Y=[];Sv=[]
        for P in T:
            r=dt; Y.append(y); first=1
            while r>1e-12:
                v,s=M(P,np.exp(y)); h=min(r,.08/max(abs(v-d),1e-9)); y=min(y+h*(v-d),-1e-3); r-=h
                if first: Sv.append(s); first=0
                if y<-9: break
            if y<-9: break
        if y<-9: st='does not close'; break
        if old is not None and abs(y-old)<2e-3: st='CLOSES'; break
        df=None if old is None else abs(y-old); old=y
    print('  [change over the last half period %s]'%df if st=='open' else '',end=''); print('  delta %.2f: %s, half periods %d, c2 in [%.3f,%.3f], mean s %.3f, H*mean s %.2f'%(d,st,per+1,np.exp(min(Y)),np.exp(max(Y)),np.mean(Sv),np.mean(Sv)*b.H),flush=True)
