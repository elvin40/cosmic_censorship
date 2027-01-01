"""Newton iteration for (h,H) with damping by the residual norm, for poor starts. usage: damped.py start out ne k eps N q [H [maxit [shifts]]]"""
from cont import *
def resn(s,h,H):
    """rms residual"""
    lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); M=s.M; out=np.zeros(s.N)
    def one(i):
        u=np.ascontiguousarray(h[i]); v=np.ascontiguousarray(u[1:]); f=np.zeros_like(v); lib_.rhs(s.q,s.nx,*(pt(z) for z in (v,M['A'],M['I1'],M['AC'],M['D'],M['DL'],M['x'],M['xi'],f))); R=np.zeros((s.q,s.nx)); d=dd([mp.mpf(H)*mp.mpf(s.ds[i])])[0]; lib_.res(s.q,s.nx,pt(u),pt(f),pt(s.add),pt(d),pt(R)); out[i]=((R/s.ds[i])**2).mean()*s.ds[i]
    with TP(s.th) as p: list(p.map(one,range(s.N)))
    return np.sqrt(out.sum()) if np.isfinite(out).all() else np.inf
def damped(s,h,H,it=40,tol=1e-9,tag='',shift=()):
    """shift: values of the shift for the first steps (the matrix uses L-shift, which keeps the step bounded when a rate is close to 0)"""
    r0=resn(s,h,H); t=time.time(); s.tr=[]
    for i in range(it):
        lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); z=shift[i] if i<len(shift) else 0.; lib_.setshift(ct.c_double(z)); dh,dH,_=s.step(h,[H,0.],-1.); a=min(1.,.5/abs(dh).max(),.1*H/abs(dH)); nd=np.sqrt((dh**2).mean())
        while True:
            g=np.stack([h[...,0]+a*dh,h[...,1]],-1); g[1:,0]=g[:-1,-1]; g[0,0]=-g[-1,-1]; r=resn(s,g,H+a*dH)
            if r<(1-a/8)*r0 or a<.004: break
            a/=2
        h,H,r0=g,H+a*dH,r; print(tag,'z %g it %d residual rms %.2e step %.1e a %.3f P %.8f %.0fs'%(z,i,r,nd,a,2*H,time.time()-t),flush=True); s.tr.append((r,nd))
        if a==1 and nd<tol and z==0: return h,H,True
        if a<.004 and z==0: return h,H,False
    return h,H,False
if __name__=='__main__':
    a=sys.argv; f=D0+'/st/'+a[1]+'.npz'; ne,k,eps,N,q=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]); s0,h0=load(f)[:2] if os.path.exists(f) else (None,None); n=DDSol(ne,k,eps,N,q,mesh(s0,h0,N) if s0 else None,xmesh(s0,h0,ne,k,eps) if s0 else None); h,H=start(a[1],n); H=float(a[8]) if len(a)>8 and float(a[8])>0 else H[0]
    h,H,ok=damped(n,h,H,it=int(a[9]) if len(a)>9 else 40,tag=a[1],shift=[float(v) for v in a[10].split(',')] if len(a)>10 else ()); print(ok)
    if ok: n.c0=None; n.save(D0+'/st/'+a[2],h,[H,0.],-1.,True); report(a[2],n,h[...,0],H)
