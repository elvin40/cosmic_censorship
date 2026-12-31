"""Newton iteration with separate treatment of the nearly singular directions. For random right sides g (rough, at all stages) the solutions of J v=g lie almost in the span of the first right singular vectors.
Step = rest (Newton step without its part in that span) + part in the span. The part in the span is taken only when the rest is below tolr, and with rms size at most cap.
usage: valley.py start out ne k eps N q r cap tolr maxit   (r = number of directions; the start is used on its own mesh if the sizes agree)"""
from damped import *
if __name__=='__main__':
    a=sys.argv; ne,k,eps,N,q=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]); r,cap,tolr,mx=int(a[8]),float(a[9]),float(a[10]),int(a[11]); src=a[2] if os.path.exists(D0+'/st/'+a[2]+'.npz') else a[1]
    s0,h0=load(D0+'/st/'+src)[:2]; n=DDSol(ne,k,eps,N,q,s0.sb,s0.br) if (s0.ne,s0.k,s0.N,s0.q)==(ne,k,N,q) and s0.br is not None else DDSol(ne,k,eps,N,q,mesh(s0,h0,N),xmesh(s0,h0,ne,k,eps)); h,H=start(src,n); H=H[0]
    n.th=int(os.environ.get('TH','14')); n.c0=None; n.tr=[]; lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); lib_.setshift(ct.c_double(0.)); w=np.sqrt((n.ds[:,None]*np.ones(q+1)/(q+1))[:,:,None]/n.nx*np.ones(n.nx)); pk=lambda d,x:np.r_[(d*w).ravel(),x]; t=time.time(); rng=np.random.default_rng(0)
    for i in range(mx):
        dh,dH,R,ex=n.step(h,[H,0.],-1.,None,rng.normal(size=(4,n.N,n.q,n.nx))*n.ds[None,:,None,None]); U,S,_=np.linalg.svd(np.array([pk(*e) for e in ex]).T,full_matrices=False); d=pk(dh,dH); c=U.T@d; U=U[:,:r]; rest=d-U@(U.T@d); rn=np.linalg.norm(rest); cn=np.linalg.norm(c[:r]); f=min(1.,cap/cn) if rn<tolr else 0.; un=lambda v:(v[:-1].reshape(dh.shape)/w,v[-1])
        e,eH=un(rest); al=min(1.,.6/abs(e).max()); D_,DH=un(al*rest+f*(U@(U.T@d))); h=np.stack([h[...,0]+D_,h[...,1]],-1); h[1:,0]=h[:-1,-1]; h[0,0]=-h[-1,-1]; H+=DH
        print('it %d eq.res %.1e | singular values'%(i,R),' '.join('%.1e'%v for v in S),'| step parts',' '.join('%+.1e'%v for v in c),'| rest rms %.1e max %.1e factor %.2f | factor in the span %.2f | P %.8f %.0fs'%(rn,abs(e).max(),al,f,2*H,time.time()-t),flush=True)
        n.tr.append((R,np.linalg.norm(d))); n.save(D0+'/st/'+a[2],h,[H,0.],-1.,False)
        if f==1. and al==1. and np.linalg.norm(d)<1e-6: break
