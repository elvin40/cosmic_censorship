"""The moving cone over the rest of the half period, tau_x=0.75-H ... tau_e. Explicit weight w(t)=X^2(1+X^2)^(-(A+2)/2)(1-x), A=clip(2 sqrt(3/g)-3,2,Amax), running maximum,, g=d log rho_c/dt (A=Amax for g<=0): local optimum of Proposition 2 of QUADRATIC_PASSAGE.
(1) budget: sum over the steps of log norm of the step on ker b (b=exact adjoint solution from the passage) minus log growth of the axis v (b(v)=1, v from h_x): angular contraction, by region.
(2) chain: cone with a prescribed axis at each node, exit cone (h_x, w_x, gamma GX) converted into the first cone, then gamma propagated step by step with the matrix inequality (quad.nxt). usage: moving.py K stride tau_e m names"""
from join import *
GD=float(os.environ.get('GD',.4)); AMX=float(os.environ.get('AMX',10)); AMN=float(os.environ.get('AMN',2))
def Aof(f):
    g=f['rcd']/f['rc']; return AMX if g<=0 else float(np.clip(2*np.sqrt(3/g)-3,AMN,AMX))
def plateauL(b,f,eta=1.):
    """density of the functional int L y dV of Theorem 2: x L, log x -> log x-eta, core factor, times (1-x)"""
    x=b.x; X=x/f['rc']; Z=2.08*b.H; mu=zeros(Z)[0]; Lc=-np.log(f['rc']); xx=np.maximum(x,1e-12); q=np.clip((eta-np.log(xx))/(Lc+eta),1e-12,1.); z=np.minimum(Z*np.sqrt(q),Z-CUT); l=mu*np.log(z)+jve_log(mu,z); return np.exp(l-l.max())*xx*X**2/(1+X**2)*np.maximum(1-x,0)
CUT=float(os.environ.get('CUT',1.5))
def wE(b,f,A=None): X=b.x/f['rc']; A=Aof(f) if A is None else A; return X**2*(1+X*X)**(-(A+2)/2)*np.maximum(1-b.x,0)
def topvec(b,f,F,A,dA):
    """top eigenvector of the symmetric part of the generator in the weight w_E, modulo V_x: uses the background at one time (and the rate of A)"""
    x=b.x; X=x/f['rc']; g=f['rcd']/f['rc']; u=2-(A+2)*X*X/(1+X*X); c=np.maximum(1-x,1e-300); tr=(f['B']-x)/c; tr[-1]=1-f['a'][-1]
    j=1.5*f['a']*f['W']-.5+.5*(-g*u-dA/2*np.log1p(X*X)-np.r_[0,(f['B']-x)[1:]/x[1:]]*u+tr); i=F.r>0; r=F.r[i]; M=f['K'][np.ix_(i,i)]*r[:,None]/r[None]; M=(M+M.T)/2+np.diag(j[i]); e=F.e[i]; M=M-np.outer(M@e,e); M=M-np.outer(e,e@M)-1e4*np.outer(e,e); w,U=np.linalg.eigh((M+M.T)/2); o=np.zeros(b.N); o[i]=U[:,-1]; return o
if __name__=='__main__':
    KI=os.environ.get('KINDS','E,id,LR').split(','); AX=os.environ.get('AXES','h,b,L').split(','); K,st,te,m=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
    for nm in sys.argv[5:]:
        s=Hp(nm,K); b=s.b; R=s.R; ke=int(np.argmin(abs(s.tau-te))); ks=list(range(ke%st,ke+1,st)); ks=sorted(set([0]+ks)); F=s.F; v=s.v; B=s.B
        tC=next((s.tau[k] for k in range(K,0,-1) if F[k]['th'][-1]*F[k-1]['th'][-1]<0 and s.tau[k]<-.2),np.nan); t9=next((s.tau[k] for k in range(K) if s.tau[k]>-.75*R.H and abs(F[k]['th'][-1])<.9),np.nan)
        for kind in KI:
            fr=[]; A0=AMN; AA=[]
            for k in ks:
                
                if kind=='E': A0=max(A0,Aof(F[k])) if k else AMN; w=wE(b,F[k],A0); AA.append(A0)
                elif kind=='LR': w=plateauL(b,F[k])/np.maximum(plateau(b,F[k]),1e-300); i1=np.argmin(abs(b.x-F[k]['rc'])); p4=wE(b,F[k],4.); w=w/w[i1]+1e-2*p4/p4[i1]
                else: w=weight_e(b,F[k],'rv',B[k],dict(v=v[k]))
                fr.append(Fw(b,F[k],w))
            # exact pair: b_k normalized so that b_k(v_k)=1 with v_{k+1}=S v_k
            vt=v[0]/(B[0]@v[0])*1.; out=[]; q=v[0].copy(); ang=[]
            for i in range(len(ks)-1):
                S=np.eye(b.N)
                for r in range(ks[i],ks[i+1]): S=s.S[r]@S
                Fa,Fb=fr[i],fr[i+1]; qa,Ta=data(R,Fa,m); M=Fb.pr(Fb.r[:,None]*(S@Ta)); ba=un(Ta.T@B[ks[i]]); pa=un(Fa.pr(Fa.r*q)); q1=S@q; gr=np.log(np.linalg.norm(Fb.pr(Fb.r*q1))/np.linalg.norm(Fa.pr(Fa.r*q))); Mk=M-np.outer(M@ba,ba); out.append(np.log(np.linalg.norm(Mk,2))-gr); q=q1/abs(q1).max(); ang.append((ba@(qa.T@pa))**2)
            out=np.array(out); t=s.tau[np.array(ks[1:])]; reg=lambda a,c:out[(t>a)&(t<=c)].sum()
            print('%s H %.2f w %s | theta_C=0.9 at %.2f, 0 at %.2f | log(angle) change: plateau %.2f, front outside the core %.2f (to zero at C %.2f), total %.2f, largest partial sum %.2f | min cos2(b,v) %.3f, at tau_e %.3f'%(nm,R.H,kind,t9,tC,reg(-99,t9),reg(t9,9),reg(t9,tC),out.sum(),np.cumsum(out).max(),min(ang),ang[-1]),flush=True)
            if os.environ.get('V'): print('   ',' '.join('%.2f:%.2f'%p for p in zip(t,out)))
            ax={'h':lambda k:F[k]['hx'],'R':lambda k:plateau(b,F[k])*F[k]['th'],'v':lambda k:v[k]}; fd={'b':lambda k:B[k],'L':lambda k:b.Q*plateauL(b,F[k])*F[k]['th']}
            if kind=='E' and 'T' in AX: dA=np.gradient(np.array(AA),s.tau[np.array(ks)]); tv={k:topvec(b,F[k],fr[i],AA[i],dA[i]) for i,k in enumerate(ks)}
            def axv(a,k,Fr_):
                if a=='T': return tv[k]
                if a in ax: return un(Fr_.pr(Fr_.r*ax[a](k)))
                return un(Fr_.pr(np.where(Fr_.r>0,fd[a](k)/np.where(Fr_.r>0,Fr_.r,1),0)))
            for a in AX:
                y=np.log(GX); F0=Fr(R,0,(2.,-2.,1.),f=F[0]); y=nxt(*pieces(R,F0,fr[0],np.eye(b.N),m,None,axv(a,0,fr[0])),GX)[0]; y=y if y<0 else -99.; Y=[y]      # conversion: exit cone (axis h_x, weight w_x, gamma GX) into the first cone
                for i in range(len(ks)-1):
                    S=np.eye(b.N)
                    for r in range(ks[i],ks[i+1]): S=s.S[r]@S
                    Fa,Fb=fr[i],fr[i+1]; ua,ub=axv(a,ks[i],Fa),axv(a,ks[i+1],Fb); y=nxt(*pieces(R,Fa,Fb,S,m,ua,ub),np.exp(y))[0]; y=y if y<0 else -99.; Y.append(y)   # y>0: no valid result
                    if y<-12: break
                pas=''
                if y>-12:                       # passage from the last node to the exit in the same frame
                    S=np.eye(b.N)
                    for r in range(ke,K): S=s.S[r]@S
                    Fx=Fr(R,K,(2.,-2.,1.),f=F[K]); pc=pieces(R,fr[-1],Fx,S,m,axv(a,ke,fr[-1]),None); o=nxt(*pc,np.exp(y))[0]; lo,hi=1e-4,.99
                    for _ in range(18):
                        g=(lo*hi)**.5
                        if nxt(*pc,g)[0]>np.log(GX): hi=g
                        else: lo=g
                    pas=' | passage: threshold %.4f, exit gamma %.3f (needed > %.2f)'%(hi,np.exp(o),GX)
                # closed cycle without the exit cone: gamma GD in the first cone, chain, passage back into the first cone
                y=np.log(GD)
                for i in range(len(ks)-1):
                    if y<-12: break
                    S=np.eye(b.N)
                    for r in range(ks[i],ks[i+1]): S=s.S[r]@S
                    y=nxt(*pieces(R,fr[i],fr[i+1],S,m,axv(a,ks[i],fr[i]),axv(a,ks[i+1],fr[i+1])),np.exp(y))[0]; y=y if y<0 else -99.
                if y>-12:
                    S=np.eye(b.N)
                    for r in range(ke,K): S=s.S[r]@S
                    z=nxt(*pieces(R,fr[-1],fr[0],S,m,axv(a,ke,fr[-1]),axv(a,0,fr[0])),np.exp(y))[0]; pas+=' | cycle in the moving cone: %.2f -> %.3f at tau_e -> %.3f after the passage'%(GD,np.exp(y),np.exp(z))
                Y=np.exp(Y); print('    axis %s: exit cone %.2f, converted %.3f, min %.3f, at tau_e %s ; %s'%(a,GX,Y[0],Y.min(),'%.3f'%Y[-1] if y>-12 else 'lost at tau %.2f'%s.tau[ks[len(Y)-1]],' '.join('%.2f'%z for z in Y[::max(1,len(Y)//12)])+pas),flush=True)
