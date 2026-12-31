"""Cut S=N cap {tau=T} of the cone N of an ideal point O (tau=-inf) in vacuum Bianchi II / Kasner. Hubble-normalized, H(T)=1.
Every ray is labelled by its direction at S; positions and first variations are integrated to O. No grid derivatives."""
import numpy as np, json, sys
r3=np.sqrt(3)
def de(n,h):          # double-exponential nodes on (0,1): w, 1-w, weight
    u=(np.arange(n)-(n-1)/2)*h; s=np.pi/2*np.sinh(u); w=1/(1+np.exp(-2*s)); wc=1/(1+np.exp(2*s))
    return w,wc,h*np.pi*np.cosh(u)*w*wc
def sig(Sp,Sm): return np.array([-2*Sp,Sp+r3*Sm,Sp-r3*Sm])
def cut(Sp0,k,typ,n=56,h=.115,dt=.02,tmin=-70):
    """typ 'II': Sm=k(2-Sp); 'I': fixed point (Sp0,k)"""
    w,wc,ww=de(n,h); a,ac=np.pi/2*w,np.pi/2*wc; A,F=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
    sa,ca,sf,cf=np.sin(a)[A],np.sin(ac)[A],np.sin(a)[F],np.sin(ac)[F]; W=(np.pi/2)**2*ww[A]*ww[F]
    out=[]
    for s3 in (1,-1):   # two octants; the group of pi rotations gives the rest (factor 4)
        om=np.array([ca,sa*cf,s3*sa*sf]); d1=np.array([-sa,ca*cf,s3*ca*sf]); d2=np.array([0*sa,-sa*sf,s3*sa*cf])
        out.append((om,d1,d2,W))
    om,d1,d2=[np.stack([o[i] for o in out],-1).reshape(3,-1) for i in range(3)]; W=np.stack([o[3] for o in out],-1).ravel()
    def bg(Sp):
        Sm=k*(2-Sp) if typ=='II' else k; q=2*(Sp*Sp+Sm*Sm); N1=np.sqrt(max(0,4/3*(1-q/2))) if typ=='II' else 0.
        return Sm,q,N1
    N1T=bg(Sp0)[2]
    def rhs(b,Y):       # b=(Sp,logA1..3,logh); Y=(n,y,dn1,dy1,dn2,dy2)
        Sp=b[0]; Sm,q,N1=bg(Sp); S=sig(Sp,Sm); K=1+S
        db=np.concatenate([[1.5*N1**2*(2-Sp)],K,[-(1+q)]]); wgt=np.exp(-b[1:4]-b[4])[:,None]; nu=3*N1
        n,y=Y[0],Y[1]; e=(K[:,None]*n*n).sum(0)
        f=lambda n:np.array([0*n[0],-nu*n[0]*n[2],nu*n[0]*n[1]])
        dY=np.empty_like(Y); dY[0]=(e-K[:,None])*n+f(n); v=wgt*n; dY[1]=v; dY[1,0]+=1.5*N1T*(y[1]*v[2]-y[2]*v[1])
        for i in (2,4):
            m,z=Y[i],Y[i+1]; de_=2*(K[:,None]*n*m).sum(0)
            dY[i]=(e-K[:,None])*m+de_*n+nu*np.array([0*m[0],-m[0]*n[2]-n[0]*m[2],m[0]*n[1]+n[0]*m[1]])
            u=wgt*m; dY[i+1]=u; dY[i+1,0]+=1.5*N1T*(z[1]*v[2]+y[1]*u[2]-z[2]*v[1]-y[2]*u[1])
        return db,dY
    b=np.array([Sp0,0,0,0,0.]); Y=np.zeros((6,3,om.shape[1])); Y[0]=om; Y[2]=d1; Y[4]=d2; t=0.
    while t>tmin:
        H=-dt
        a1,A1=rhs(b,Y); a2,A2=rhs(b+H/2*a1,Y+H/2*A1); a3,A3=rhs(b+H/2*a2,Y+H/2*A2); a4,A4=rhs(b+H*a3,Y+H*A3)
        b=b+H/6*(a1+2*a2+2*a3+a4); Y=Y+H/6*(A1+2*A2+2*A3+A4); t-=dt
    x=-Y[1]*1.; T=[-Y[3],-Y[5]]   # point of S relative to O; tangents (coordinates at H(T)=1, A(T)=1)
    x=-(Y[1]); fr=lambda d:np.array([d[0]+1.5*N1T*(x[2]*d[1]-x[1]*d[2]),d[1],d[2]])
    # integration ran from S to O, so Y[1] = position of O relative to S; S relative to O = inverse = -Y[1]
    X=[fr(d) for d in T]; nu=3*N1T; c=np.zeros((3,3,3)); c[1,2,0]=nu; c[2,1,0]=-nu
    G=.5*(c-np.einsum('jki->ijk',c)+np.einsum('kij->ijk',c)); Sm,q,_=bg(Sp0); K=1+sig(Sp0,Sm)
    dn=[d+np.einsum('ip,jp,ijk->kp',Xa,om,G) for d,Xa in zip((d1,d2),X)]
    g=np.einsum('akp,bkp->abp',X,X); det=g[0,0]*g[1,1]-g[0,1]**2; gi=np.array([[g[1,1],-g[0,1]],[-g[0,1],g[0,0]]])/det
    B=np.einsum('akp,bkp->abp',dn,X); Ks=np.einsum('akp,k,bkp->abp',X,K,X); HS=np.einsum('abp,abp->p',gi,B); trK=np.einsum('abp,abp->p',gi,Ks)
    z=np.einsum('akp,k,kp->ap',X,K,om); z2=np.einsum('abp,ap,bp->p',gi,z,z); C=B+Ks; th=HS+trK; tho=HS-trK
    CC=np.einsum('abp,bcp,cdp,dap->p',gi,C,gi,np.transpose(C,(1,0,2))); s2=CC-th**2/2
    dA=4*W*np.sqrt(np.abs(det)); I=lambda f:float((f*dA).sum()); ar=I(1+0*W); asym=np.nanmax(np.abs(B[0,1]-B[1,0])/np.sqrt(np.abs(det)))
    vol=I(x[2]*om[2]); pr=s2*dA/I(s2); m=(pr>0)
    return dict(Sp=Sp0,q=q,area=ar,vol=abs(vol),twom_R=1+I(th*(-HS+trK))/16/np.pi,willmore=I(HS**2)/16/np.pi,torsion=I(z2)/4/np.pi,
      shear=I(s2)/4/np.pi,theta2=I(th**2)/16/np.pi,entropy=float(-(pr[m]*np.log(pr[m]/(dA[m]/ar))).sum()),iso=36*np.pi*vol**2/ar**3,
      theta_out_min=float(tho.min()),dareadtau=I(th)-2*(1+q)*ar,asym=float(asym))
if __name__=="__main__":
    show=lambda r:print(" ".join(f"{k}={v:.5f}" if abs(v)>1e-4 else f"{k}={v:.1e}" for k,v in r.items()),flush=True)
    print("control Kasner (-1,2,2)/3; CENTER.md: 2m/R=0.653502, |S|=68.013362/9*... (H=1/(3t))")
    for n,h in((40,.15),(56,.115)): show(cut(1.,0.,'I',n,h))
    P=np.array([(1-5**.5)/4,.5,(1+5**.5)/4]); S=3*P-1; Sp=-S[0]/2; Sm=(S[1]-S[2])/2/r3; k=Sm/(2-Sp)
    print("golden Kasner state, two labellings"); show(cut(Sp,Sm,'I'))
    # other end of the line Sm=k(2-Sp) on the circle
    ro=np.roots([1+k*k,-4*k*k,4*k*k-1]); Sq=min(ro); show(cut(Sq,k*(2-Sq),'I'))
    print("golden Bianchi II orbit, from tau=+inf (Sp=%.5f) to the singularity (Sp=%.5f)"%(Sp,Sq)); rows=[]
    for x in (1e-6,1e-4,1e-2,.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.95,.99,.9999,1-1e-6):
        r=cut(Sp+(Sq-Sp)*x,k,'II'); rows.append(r); show(r); json.dump(rows,open('loop.json','w'))
