"""Homotopy F(u)=s F(u0), s from 1 to 0, u=(h,H), by continuation in the arc length (ladder/hom.py with the double-double linear algebra). Saves every accepted point; resumes from the saved point with F0 stored.
usage: homo.py start out ne k eps N q ds maxstep  ; a start stored on a mesh of the same size is used on its own mesh"""
from damped import *
def Fst(s,h,H):
    """residual at the stages, scaled as in step(): (N,q,nx)"""
    M=s.M; out=np.zeros((s.N,s.q,s.nx))
    def one(i):
        u=np.ascontiguousarray(h[i]); v=np.ascontiguousarray(u[1:]); f=np.zeros_like(v); lib_.rhs(s.q,s.nx,*(pt(z) for z in (v,M['A'],M['I1'],M['AC'],M['D'],M['DL'],M['x'],M['xi'],f))); R=np.zeros((s.q,s.nx)); d=dd([mp.mpf(H)*mp.mpf(s.ds[i])])[0]; lib_.res(s.q,s.nx,pt(u),pt(f),pt(s.add),pt(d),pt(R)); out[i]=R
    with TP(s.th) as p: list(p.map(one,range(s.N)))
    return out
if __name__=='__main__':
    a=sys.argv; ne,k,eps,N,q=int(a[3]),int(a[4]),float(a[5]),int(a[6]),int(a[7]); ds=float(a[8]); dmax=float(a[9]); fo=D0+'/st/'+a[2]; WS=.05
    if os.path.exists(fo+'.npz'): z=np.load(fo+'.npz'); n=DDSol(ne,k,eps,N,q,z['sb'],z['br']); h,H=np.stack([z['h'],z['hl']],-1),float(z['H']); F0,sg,ds=z['F0'],float(z['s']),float(z['ds']); T=(z['Th'],float(z['TH']),float(z['Ts']))
    else: s0,h0=load(D0+'/st/'+a[1])[:2]; n=DDSol(ne,k,eps,N,q,s0.sb,s0.br) if (s0.ne,s0.k,s0.N,s0.q)==(ne,k,N,q) and s0.br is not None else DDSol(ne,k,eps,N,q,mesh(s0,h0,N),xmesh(s0,h0,ne,k,eps)); h,H=start(a[1],n); H=H[0]; h[1:,0]=h[:-1,-1]; h[0,0]=-h[-1,-1]; F0=Fst(n,h,H); sg=1.; T=None
    n.c0=None; n.tr=[]; n.th=int(os.environ.get('TH','14')); lib_.setbeta(ct.c_double(0.),ct.c_double(0.),0); lib_.setshift(ct.c_double(0.)); wt=(n.ds[:,None]*np.ones(q+1)/(q+1))[:,:,None]/n.nx; dot=lambda p,r:(wt*p[0]*r[0]).sum()+p[1]*r[1]+WS**2*p[2]*r[2]; nrm=lambda p:np.sqrt(dot(p,p)); t0=time.time()
    print('rms of F0 %.2e'%np.sqrt((F0**2).mean()),flush=True)
    if T is None: _,_,_,ex=n.step(h,[H,0.],-1.,None,F0[None]); b=ex[0]; T=(-b[0],-b[1],-1.); m=nrm(T); T=tuple(v/m for v in T); print('start direction ds/dl %.3e'%T[2],flush=True)
    Tp=None; dsp=1.
    for it in range(400):
        if sg<0 and T[2]<0: T=tuple(-v for v in T); Tp=None                              # overshoot: go back
        if sg*T[2]<0: ds=min(ds,1.0001*abs(sg/T[2]))
        while True:
            cu=.5*ds*ds if Tp is not None else 0.; pr=[ds*T[i]+(cu*(T[i]-Tp[i])/dsp if cu else 0.) for i in range(3)]; v=np.stack([h[...,0]+pr[0],h[...,1]],-1); v[1:,0]=v[:-1,-1]; v[0,0]=-v[-1,-1]; vH=H+pr[1]; g=sg+pr[2]; ok=False; last=np.inf; tr=[]
            for j in range(5):
                dh,dH,_,ex=n.step(v,[vH,0.],-1.,None,F0[None]); b=(ex[0][0],ex[0][1],1.)                    # d(u)=-(J^-1 F) , b=J^-1 F0 ; F-(g+e)F0=0
                aa=(dh+g*b[0],dH+g*b[1],0.); c=dot(T,(v[...,0]-h[...,0],vH-H,g-sg))-ds; e=(-c-dot(T,aa))/dot(T,b); d=(aa[0]+e*b[0],aa[1]+e*b[1],e); nd=nrm((d[0],d[1],0.)); tr.append(nd)
                if not np.isfinite(nd): break
                v=np.stack([v[...,0]+d[0],v[...,1]],-1); v[1:,0]=v[:-1,-1]; v[0,0]=-v[-1,-1]; vH+=d[1]; g+=e
                if nd<max(4e-2*ds,1e-9): ok=True; break
                if nd>.6*last or nd>2*ds: break
                last=nd
            if ok: break
            ds/=2.5; print('   reject',['%.0e'%x for x in tr],'ds %.1e'%ds,flush=True); assert ds>1e-7
        m=nrm(b); sgn=np.sign(dot(b,T)); Tp,dsp=T,ds; T=tuple(sgn*x/m for x in b); h,H,sg=v,vH,g
        print('%d s %.6f ds %.1e P %.7f it %d ds/dl %.2e %.0fs'%(it,sg,ds,2*H,j,T[2],time.time()-t0),flush=True)
        if j<=2: ds=min(ds*(3. if j<=1 else 1.8),dmax)
        n.save(fo,h,[H,0.],-1.,False); z=dict(np.load(fo+'.npz')); np.savez(fo+'.tmp.npz',**z,F0=F0,s=sg,ds=ds,Th=T[0],TH=T[1],Ts=T[2]); os.replace(fo+'.tmp.npz',fo+'.npz')
        if abs(sg)<2e-3: break
    h,H,ok=n.newton(h,[H,0.],out=D0+'/st/'+a[2]+'_end',it=15); print('converged',ok); report(a[2],n,h[...,0],H[0])
