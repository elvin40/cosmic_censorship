"""Rigorous column test. For a unit vector e=(field j,m0,n0,phase) find x (any floating-point method) with Ux close to e and bound |e-Ux|/|e| and |x|/|e| rigorously:
the value of U x at the exact double vector x is computed by plain loops (kern.c) with a priori bounds of all rounding errors; omitted coefficients of the reference are bounded by the operator norm.
usage: cols.py core CFG            build the approximate inverse of the core block (floating point, any quality is allowed)
       cols.py run CFG LIST OUT [k/n]   (k/n: every n-th entry, start k)   LIST: json with "list" [[j,m0,n0,..],..] ; OUT: jsonl, one line per column, existing lines are skipped"""
import sys,time,ctypes,math
from common import *
from fractions import Fraction as Fr
HERE=os.path.dirname(os.path.abspath(__file__)); L=ctypes.CDLL(os.path.join(HERE,'kern.so')); D=np.ctypeslib.ndpointer(float,flags='C'); I=np.ctypeslib.ndpointer(np.intp,flags='C'); z_=ctypes.c_ssize_t; d_=ctypes.c_double
L.mm.argtypes=[z_,z_,z_,D,D,D]; L.conv.argtypes=[z_,I,I,z_,z_,z_,z_,D,D,D]; L.oinv.argtypes=[z_,z_,ctypes.c_int,ctypes.c_int,d_,d_,D,D,D,ctypes.c_void_p]
PI,PJ=(np.array(q,np.intp) for q in zip(*PAIRS))
def mm(A,B): C=np.empty((A.shape[0],B.shape[1])); L.mm(*A.shape,B.shape[1],np.ascontiguousarray(A),np.ascontiguousarray(B),C); return C
class Kern:
    """multiplier functions on T points in tau, scaled by k2^q; |q|<Nr"""
    def __init__(k,S,Mr,Nr,T):
        k.Nr,k.T=Nr,T; w=S.ref['wfull'][:,:Mr,:Nr]; R,Rp=multipliers(w); A,Ap=multipliers(w,True); q=np.arange(-Nr+1,Nr); aq=abs(q); sg=1-2*(aq%2); pw=np.array([S.pw(int(x)) for x in q]); k.K=np.zeros((len(PAIRS),2,2*Nr-1,T)); k.A=np.zeros((len(PAIRS),2*Nr-1)); k.Mr=Mr
        for p,(i,j) in enumerate(PAIRS):
            s=(SM[i]+SM[j])%2; m=np.arange(s,Mr,2); mu_=np.where(m==0,1.,2.); k.A[p]=(mu_[:,None]*(A[i,j][m]+Ap[i,j][m]))[:,aq].sum(0)*pw
            for par in (0,1):
                X=((R[i,j]+(1-2*par)*(1-2*(np.arange(Nr)%2))*Rp[i,j])[m]).T; k.K[p,par]=mm(np.stack([X.real,X.imag],2).reshape(Nr,-1),S.tab(s,len(m),T,mu_))[aq]*pw[:,None]
class Cols:
    def __init__(s,cfg):
        s.c=cfg; s.N=N=Norm(cfg['k1'],cfg['k2'],cfg['g']); R=[load(os.path.join(HERE,cfg['ref']),*q,N) for q in cfg['rig']]; s.ref=R[0]; s.mu=s.ref['mu']; s.K2=N.K2(s.mu); s.tails=[(q,r['tail']*s.K2*1.0001) for q,r in zip(cfg['rig'],R)]; s.P={}; s.T={}; s.K={}
        z=s.ref; t=z['a'].copy(); s.Ma,s.Na=t.shape[1:]; s.V=None
    def pw(s,n):
        if n not in s.P: s.P[n]=float(Fr(s.N.k2)**n)
        return s.P[n]
    def tab(s,par,K,T,mult):
        """rows (cos, -sin) of m=2k+par at tau_l=2 pi l/T, times mult"""
        if (par,T) not in s.T or s.T[par,T].shape[0]<2*K: kk=2*np.arange(K+40)+par; a=np.pi*((kk[:,None]*np.arange(T))%(2*T))/T; s.T[par,T]=np.stack([np.cos(a),-np.sin(a)],1).reshape(-1,T)
        return s.T[par,T][:2*K]*np.repeat(mult,2)[:,None]
    def kern(s,Mr,Nr,T):
        if (Mr,Nr,T) not in s.K: s.K[Mr,Nr,T]=Kern(s,Mr,Nr,T)
        return s.K[Mr,Nr,T]
    def TA(s,x,lam,n0,Mr,Nr,Ko=None,No=None,rig=False):
        """t=O^-1(lam a + A x), x (4,N,K,2) scaled by k2^(n-n0). Returns t (4,No,Ko,2) and, if rig, bounds E (4,No,Ko) of the modulus of the error (without the tail of the reference)"""
        _,N,K,_=x.shape; Ko=Ko or K; No=No or N; Kr=(Mr+1)//2+1; need=2*(2*(K+Kr)+2); T=next(t for t in (96,128,160,192,224,256,288,320,384,448,512,640,768,1024,1536,2048) if 2*t>=need); k=s.kern(Mr,Nr,T); H=N+Nr-1; X=np.zeros((4,H,T)); G=np.zeros((4,H)); lo=min(Nr-1,N-1); neg=np.array([s.pw(-2*q) for q in range(lo+1)])
        for i in range(4):
            mult=np.where(2*np.arange(K)+SM[i]==0,1.,2.); X[i,Nr-1:]=mm(x[i].reshape(N,2*K),s.tab(SM[i],K,T,mult)); X[i,Nr-1-lo:Nr]=(X[i,Nr-1:Nr+lo]*neg[:,None])[::-1]
            if rig: G[i,Nr-1:]=(abs(x[i]).sum(2)*mult).sum(1); G[i,Nr-1-lo:Nr]=(G[i,Nr-1:Nr+lo]*neg)[::-1]
        W=np.empty((4,No,T)); L.conv(len(PAIRS),PI,PJ,Nr,N,No,T,k.K,X,W); y=np.empty((4,No,Ko,2)); ey=np.zeros((4,No)); nn=np.arange(No)
        for i in range(4): y[i]=mm(W[i],s.tab(SM[i],Ko,T,np.ones(Ko)/T).T).reshape(No,Ko,2)
        y[0,::2]=0
        if rig:
            n_op=2*K+2*Kr+4*(2*Nr)+T+80; Gm=1.01*n_op*u
            for p,(i,j) in enumerate(PAIRS): ey[i]+=np.convolve(k.A[p],G[j])[2*Nr-2:][:No] if No<=len(k.A[p])+H-1-(2*Nr-2) else np.pad(np.convolve(k.A[p],G[j])[2*Nr-2:],(0,No))[:No]
            ey*=1.4143*Gm*(1+1e-9); ey[0,::2]=0
        # mu S Gamma_1 x
        q=1/s.N.k2
        sg=(1-2*(np.arange(N)%2))[:,None,None]
        for i,v in ((1,x[0]),) if SHARP else ((1,x[0]+x[1]-sg*x[1]),(2,-x[0]),(3,x[3]-sg*x[3])):
            o=np.zeros((N+2,K,2)); ao=np.zeros(N+2); a=2*abs(v).sum(2).max(1)*(1 if i!=1 else 1)
            for n in range(N-2,-1,-1): o[n]=2*q*v[n+1]-q*q*o[n+2]; ao[n]=2*q*a[n+1]+q*q*ao[n+2]
            K_=min(K,Ko); N_=min(N,No); y[i,:N_,:K_]+=s.mu*o[:N_,:K_]; 
            if rig: assert K<=Ko and N<=No; ey[i,:N]+=s.mu*ao[:N]*(N+20)*u*1.01
        if lam:
            a=s.ref['a']; Kc,Nc=min(Ko,s.Ma//2),min(No,s.Na); p=np.array([s.pw(n-n0) if n-n0>-3000 else 0 for n in range(Nc)])
            for i in range(4): b=a[i,SM[i]::2][:Kc,:Nc].T*p[:,None]*lam; y[i,:Nc,:Kc,0]+=b.real; y[i,:Nc,:Kc,1]+=b.imag; ey[i,:Nc]+=8*u*(abs(b.real)+abs(b.imag)).max(1)
        t=np.empty((4,No,Ko,2)); E=np.zeros((4,No,Ko)) if rig else None
        for i in range(4): sp=2 if i==0 else 1; ti=np.empty((No,Ko,2)); Ei=np.zeros((No,Ko)); L.oinv(No,Ko,int(SM[i]),sp,s.mu,s.pw(-sp),y[i].copy(),ey[i].copy(),ti.reshape(No,-1),Ei.ctypes.data_as(ctypes.c_void_p) if rig else None); t[i]=ti; E is not None and E.__setitem__(i,Ei)
        return t,E
    def W(s,K,N,m0,n0,j):
        """weights of the scaled coefficients relative to e (4,N,K)"""
        kk=2*np.arange(K); n=np.arange(N)[:,None]; mu0=(1 if m0==0 else 2)*(1 if n0==0 else 2); return np.array([s.N.g[i]/s.N.g[j]*s.N.k1**(kk+SM[i]-float(m0))*np.where(kk+SM[i]==0,1,2)*np.where(n==0,1,2)/mu0 for i in range(4)])
    def core(s,f):
        """approximate inverse of the core block in weighted coordinates, float32"""
        if SHARP: return s.core_sharp(f)
        from rt import RT; from inv import build; import scipy.linalg as sl
        Mc,Nc=s.c['Mc'],s.c['Nc']; c=RT(Mc,Nc); w=np.zeros((4,Mc,Nc),complex); r=s.ref['wfull'][:,:Mc,:Nc]; w[:,:r.shape[1],:r.shape[2]]=r; U,ig=build(c,s.mu,w); V=sl.inv(U,overwrite_a=True,check_finite=False); del U
        q=s.cw(c); r=q.copy(); r[ig]=1; V*=r[:,None]; V/=q[None]; np.save(f,V.astype(np.float32))
    def core_sharp(s,f):
        import scipy.linalg as sl
        Mc,Nc=s.c['Mc'],s.c['Nc']; s.index(); U=np.eye(len(s.ci[0])); W=s.W(Mc//2,Nc,0,1,0)[...,None]*np.ones(2); v=W[s.ci]
        for q in range(len(v)): x=np.zeros((4,Nc,Mc//2,2)); x[tuple(a[q] for a in s.ci)]=1/v[q]; U[:,q]+=(s.TA(x,0.,0,s.c['Mi'],s.c['Ni'])[0][s.ci])*v
        np.save(f,sl.inv(U,overwrite_a=True,check_finite=False).astype(np.float32))
    def cw(s,c): m,n=np.broadcast_to(c.m,(4,c.M,c.N)),np.broadcast_to(c.n,(4,c.M,c.N)); X=s.N.g[:,None,None]*np.where(m==0,1,2)*np.where(n==0,1,2)*s.N.k1**m*s.N.k2**n; return np.r_[X[c.mre],X[c.mim]]
    def setcore(s,f): s.V=np.load(f,mmap_mode='r'); s.index(); assert len(s.ci[0])==s.V.shape[0]
    def index(s):
        Mc,Nc=s.c['Mc'],s.c['Nc']; m,n=np.arange(Mc)[:,None],np.arange(Nc)[None]; mask=np.array([(m%2==0)&(n%2==1),(m%2==0)&(n>=0),(m%2==0)&(n>=0),(m%2==1)&(n>=0)])
        if SHARP: mask[2:]=False
        a=[np.argwhere(mask),np.argwhere(mask&(m>0))]; a=np.concatenate([np.c_[x,np.full(len(x),h)] for h,x in enumerate(a)]); s.ci=(a[:,0],a[:,2],a[:,1]//2,a[:,3]); s.ig=None if SHARP else int(np.flatnonzero((a==[3,1,0,0]).all(1))[0])
    def column(s,j,m0,n0,ph,tol=.45,itmax=16):
        """repeat with a larger box for x and more coefficients of the reference while the rigorous bound exceeds .5"""
        for lev in range(4 if tol==.45 else 1):
            r=s.column1(j,m0,n0,ph,tol,itmax+8*lev,lev); r['lev']=lev
            if r['Z']<=.5: break
        return r
    def column1(s,j,m0,n0,ph,tol,itmax,lev):
        c=dict(s.c); dm,dn=((0,0),(24,40),(56,90),(90,150))[lev]; c['Mi']+=dm; c['Ni']+=dn; bm,bn=(c['Mc']+dm,c['Nc']+dn) if lev else (c['Mc'],c['Nc']); c['pm']+=dm; c['pn']+=dn; m0,n0=int(m0),int(n0); K=(max(bm,m0+c['pm'])+1)//2; N=max(bn,n0+c['pn']); W=s.W(K,N,m0,n0,j); W2=W[...,None]; we=s.N.g[j]*s.N.k1**m0*(1 if m0==0 else 2)*(1 if n0==0 else 2)*s.pw(n0); t0=time.time(); ok=np.ones((4,N,K,2),bool); ok[0,::2]=False; ok[:3,:,0,1]=False; ok[2 if SHARP else 4:]=False   # admissible real unknowns of Y
        def V0(z):                                       # z weighted -> x weighted, lam
            x=z.copy(); v=s.V@z[s.ci].astype(np.float32); v=v.astype(float)
            if SHARP: x[s.ci]=v; return x,0.
            l=v[s.ig]; v[s.ig]=0; x[s.ci]=v; return x,l*we   # row of lambda has weight 1
        def U(z): x,l=V0(z); xs=x/W2; lam=l; t,_=s.TA(xs,lam,n0,c['Mi'],c['Ni']); return (xs+t)*W2*ok
        e=np.zeros((4,N,K,2)); e[j,n0,m0//2,0 if ph==0 else 1]=1.
        # GMRES in the weighted coordinates, stopped by the l1 norm of the residual
        nb=np.linalg.norm(e); Q=[e/nb]; Hs=np.zeros((itmax+1,itmax)); it=0; tol2=tol
        if c.get('skip',True) and s.V is None: raise RuntimeError
        for it in range(1,itmax+1):
            q=U(Q[-1])
            for a,b in enumerate(Q): Hs[a,it-1]=np.vdot(b,q); q-=Hs[a,it-1]*b
            Hs[it,it-1]=np.linalg.norm(q); Q.append(q/Hs[it,it-1]); y=np.linalg.lstsq(Hs[:it+1,:it],np.r_[nb,np.zeros(it)],rcond=None)[0]; r=np.r_[nb,np.zeros(it)]-Hs[:it+1,:it]@y; res=sum(a*b for a,b in zip(r,Q))
            if abs(res).sum()<tol2: break
        z=sum(a*b for a,b in zip(y,Q)); x,l=V0(z); x=(x/W2)*ok; x[3,0,0,0]=0.; t1=time.time(); Z,B=s.verify(j,m0,n0,ph,x,l,we); return dict(j=j,m=m0,n=n0,ph=ph,Z=Z,B=B,it=it,ti=round(t1-t0,2),tv=round(time.time()-t1,2))
    def verify(s,j,m0,n0,ph,x,lam,we):
        """RIGOROUS upper bounds of |e-U(lam,x)|/|e| and (|lam|+|x|)/|e| for the exact numbers x*k2^(n0-n), lam"""
        c=s.c; _,N,K,_=x.shape; assert np.isfinite(x).all() and x[3,0,0,0]==0 and not x[0,::2].any() and not x[:3,:,0,1].any()
        X=(abs(x).sum(3)*s.W(K,N,m0,n0,j)).sum(); (Mr,Nr),tail=next((q for q in s.tails if q[1]*X<.02),s.tails[-1]); Ko=K+(Mr+1)//2+1; No=N+Nr; t,E=s.TA(x,lam,n0,Mr,Nr,Ko,No,True); W=s.W(Ko,No,m0,n0,j); t[:,:N,:K]+=x; ex=4*u*(abs(t)).sum(3); t[j,n0,m0//2,0 if ph==0 else 1]-=1.
        Z=((abs(t).sum(3)+1.4143*E+ex)*W).sum()+4*u; al=abs(lam)/we; Z+=tail*X
        a=s.ref['a']; Ta=a.copy(); Ta[:,:2*Ko,:No]=0; Z+=al*(s.K2*(s.N.g*nrm(Ta,s.N.k1,s.N.k2)).sum()) if Ta.any() else 0; return float(Z*(1+1e-9)),float((X+al)*(1+1e-9))
def run(cfg,lst,out,limit=None):
    done=set()
    if os.path.exists(out):
        for q in open(out):
            try: q=json.loads(q); done.add((q['j'],q['m'],q['n'],q['ph']))
            except ValueError: pass
    s=Cols(cfg); s.setcore(os.path.join(HERE,cfg['core'])); f=open(out,'a')
    for q in lst:
        j,m,n=map(int,q[:3])
        for ph in ((0,) if m==0 else (0,1)):
            if (j,m,n,ph) in done: continue
            f.write(json.dumps(s.column(j,m,n,ph))+'\n'); f.flush()
if __name__=='__main__':
    cfg=json.load(open(sys.argv[2]))
    if sys.argv[1]=='core': Cols(cfg).core(os.path.join(HERE,cfg['core']))
    else: l=json.load(open(sys.argv[3]))['list']; k,n=map(int,sys.argv[5].split('/')) if len(sys.argv)>5 else (0,1); run(cfg,l[k::n],sys.argv[4])
