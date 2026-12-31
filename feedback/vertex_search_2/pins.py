from core import *
def curvpin(S,A0,wt=1.,npt=10,seed=3):
    """residual wt*(A0-A)/A0 while A<A0; A=rms over interior points and s of Riem^2 V^2/16, V=g(K,K)|_{s=0 factor removed}"""
    rng=np.random.default_rng(seed); v=rng.normal(size=(npt,3)); Y=v/np.linalg.norm(v,axis=1)[:,None]*(.65*rng.uniform(size=(npt,1))**.4)
    if not isinstance(S.B,Cub): Y=np.stack([np.hypot(Y[:,0],Y[:,1]),0*Y[:,0],np.abs(Y[:,2]) if getattr(S.B,'refl',False) else Y[:,2]],1)
    J=S.B.jets(Y); F=[f[::2] for f in S.F]
    def ex(S,u,der):
        U=S.U(u,J,F)
        if not der:
            q=val(U,1)[:,0]*U[:,0]**2/16; A=np.sqrt((q*q).mean()); return np.array([wt*max(1-A/A0,0)]),None
        K,D=lin(U,1); q=K[:,0]*U[:,0]**2/16; A=np.sqrt((q*q).mean()); r=np.array([wt*max(1-A/A0,0)])
        if A>=A0: return r,np.zeros((1,S.N))
        D=D*(U[:,0]**2/16)[:,None,None]; D[:,0,0]+=K[:,0]*U[:,0]/8; E=S.chain(D*(q/len(q)/A)[:,None,None],u,J,F).sum(0); return r,-wt/A0*E[None]
    return ex
def echopin(S,E0,wt=1.,phase=True):
    """residual while the first and higher harmonics of X(s)=Riem^2 tau^4/16 at the center have rms below E0; second residual fixes the origin of s"""
    J=S.B.jets(np.zeros((1,3))); nt=S.nt; F=S.F; k0=np.fft.fftfreq(nt,1/nt); W=np.fft.fft(np.eye(nt),axis=0); Wi=np.fft.ifft(np.eye(nt),axis=0)
    def ex(S,u,der):
        U=S.U(u,J,F); om=u[-1]; a=np.sqrt(np.maximum(-U[:,0],1e-9)); L=(Wi@(W/(1+1j*k0*om)[:,None])).real; f=L@a
        K,D=lin(U,1) if der else (val(U,1),None); X=K[:,0]*f**4/16; Z=X-X.mean(); s=np.sqrt((Z*Z).mean()+1e-12); r=np.array([wt*max(1-s/E0,0)])
        if not der: return r,None
        if s>=E0: return r,np.zeros((1,S.N))
        Du=np.zeros((nt,1,D.shape[2])); Du[:,0,0]=-.5/a; da=S.chain(Du,u,J,F); dL=(Wi@(W*(-1j*k0/(1+1j*k0*om)**2)[:,None])).real; df=L@da; df[:,-1]+=dL@a
        dX=S.chain(D,u,J,F)*(f**4/16)[:,None]+(K[:,0]*f**3/4)[:,None]*df; return r,(-wt/E0/s*(Z/nt)@dX)[None]
    return ex
def both(*e):
    def ex(S,u,der):
        o=[q(S,u,der) for q in e]; return np.concatenate([a for a,_ in o]),(np.vstack([b for _,b in o]) if der else None)
    return ex
def amp(S,u): return curvpin(S,1e9)(S,u,False)[0]
def rms(S,u):
    U=S.U(u); q=val(U,1)[:,0]*U[:,0]**2/16; r=np.tile(np.linalg.norm(S.Y,axis=1),S.nt); return float(np.sqrt(np.median(q[r<.7]**2)))
def rank(S,u,h=1e-4):
    """singular values of the gradients (s,y) of the invariants log|I|, arg I, and J^2/I^3 (complex) at interior points: 4 means no Killing field; homothety always moves |I|"""
    rng=np.random.default_rng(5); v=rng.normal(size=(12,3)); v[:,1]+=0; Y=v/np.linalg.norm(v,axis=1)[:,None]*rng.uniform(.25,.6,size=(12,1))
    if not isinstance(S.B,Cub): return None
    def inv(Y):
        U=S.U(u,S.B.jets(Y)); V=np.zeros((len(U),100)); 
        for p in range(10): V[:,10*p:10*p+10]=U[:,15*p:15*p+10]
        from inv import IJ
        I,J,_=IJ(V); return np.stack([np.log(I),J*J/I**3],1)
    g=np.zeros((12,3,2),complex)
    for i in range(3): e=np.zeros(3); e[i]=h; a,b=inv(Y+e),inv(Y-e); t=a-b; t[:,0]-=2j*np.pi*np.round(t[:,0].imag/2/np.pi); g[:,i]=t/(2*h)
    M=np.zeros((12,4,4)); M[:,1:,:2]=g.real; M[:,1:,2:]=g.imag; M[:,0,0]=-4; return [float(x) for x in np.median(np.linalg.svd(M,compute_uv=False),0)]
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for B,M in ((Axi(6),3),(Cub(6,'D2'),0)):
        S=Solver(B,M=M); u=S.fit(diagcone([.4,.4,1.3],[2.,2.,1.]),3.)+.05*rng.normal(size=S.N)*S.sc
        for ex in ([curvpin(S,5.)]+([echopin(S,5.)] if M else [])):
            r,E=ex(S,u,True); d=rng.normal(size=S.N)*S.sc; print('pin derivative',(ex(S,u+1e-5*d,False)[0]-ex(S,u-1e-5*d,False)[0])/2e-5,E@d)
    S=Solver(Cub(8,'D2h')); p=kas(1.7); u=S.fit(diagcone(1-p,.9/np.sqrt(1-p))); u,H=S.newton(u,it=10); print(H[-1],S.fine(u),center(S,u),rank(S,u),rms(S,u))
