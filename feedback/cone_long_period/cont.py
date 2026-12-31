"""Continuation in the half period H. The term (G-B)theta/x of the field equation gets the factor 1+beta. For each H the pair (h, beta) is solved; echoing solutions of the true equation are the zeros of beta(H).
States: st/c_<H>.npz (every converged state; the run resumes from the last three). usage: cont.py start Hend dH [k q N L]   ;  L = element length in asinh(x/eps), eps=rho_min/4"""
from ddsolve import *; from seed import clock; import glob
def bnewton(s,h,H,b,it=9,tol=1e-9,verb=True,lim=3.):
    """Newton for (h,beta) at fixed H; tol on the step (quadratic convergence)"""
    t=time.time(); b=[b,0.]; s.tr=[]; s.c0=None
    for i in range(it):
        lib_.setbeta(ct.c_double(b[0]),ct.c_double(b[1]),1); h=np.ascontiguousarray(h); dh,db,r=s.step(h,[H,0.],-1.); nd=np.sqrt((dh**2).mean()); s.tr.append((r,nd))
        if verb: print('    it %d eq.res %.1e step rms %.1e max %.1e dbeta %.1e beta %.6e %.0fs rss %d'%(i,r,nd,abs(dh).max(),db,b[0]+db,time.time()-t,rss()),flush=True)
        if not np.isfinite(nd) or abs(dh).max()>lim: return h,b[0],False
        a=min(1.,.4/abs(dh).max()); u=np.ascontiguousarray((a*dh).ravel()); lib_.addto(u.size,pt(h),pt(u)); v=mp.mpf(b[0])+mp.mpf(b[1])+mp.mpf(a*db); b=[float(v),float(v-mp.mpf(float(v)))]; h[1:,0]=h[:-1,-1]; h[0,0]=-h[-1,-1]
        if a==1 and nd<tol: return h,b,True
    return h,b,False
def rmin(s,h,H): return np.exp(clock(s,h,H)[1]).min()/2
def save(s,h,H,b,f): s.save(f,h,[H,0.],-1.,True); z=dict(np.load(f+'.npz')); np.savez(f+'.tmp.npz',beta=b[0],betal=b[1],**z); os.replace(f+'.tmp.npz',f+'.npz')
if __name__=='__main__':
    a=sys.argv; Hend,dH=float(a[2]),float(a[3]); k,q,N,Lx=(int(a[4]),int(a[5]),int(a[6]),float(a[7])) if len(a)>4 else (12,6,60,.5); fs=sorted(glob.glob(D0+'/st/c_*.npz'),key=lambda f:float(f[:-4].split('c_')[-1])); past=[]
    for f in fs[-3:]: s,h,H=load(f); past.append((H,s,h,float(np.load(f)['beta'])))
    if not past: s,h,H=load(D0+'/st/'+a[1]); past=[(H,s,h,0.)]
    grid=None
    while past[-1][0]<Hend-1e-9:
        H=past[-1][0]; Hn=min(H+dH,Hend); _,s1,h1,_=past[-1]; rm=rmin(s1,h1,H); 
        if grid is None or grid.age>=4 or grid.eps>.36*rm: eps=float('%.2g'%(rm/4*.9)); ne=int(np.ceil(np.arcsinh(1/eps)/Lx)); grid=DDSol(ne,k,eps,N,q,mesh(s1,h1,N)); grid.age=0
        n=grid; n.age+=1; P=[(p[0],p[1].interp_to(p[2],n),p[3]) for p in past[-3:]]; Hs=[p[0] for p in P]; w=lag(Hs,np.array([Hn]))[0] if len(Hs)>1 else [1.]; h=sum(v*p[1] for v,p in zip(w,P)); b=float(sum(v*p[2] for v,p in zip(w,P)))
        print('H %.5f from %.5f, nx %d eps %g'%(Hn,H,n.nx,n.eps),flush=True); hh,b,ok=bnewton(n,np.stack([h,0*h],-1),Hn,b)
        if not ok: dH/=2; print('  rejected, dH %.4f'%dH,flush=True); assert dH>1e-3; continue
        save(n,hh,Hn,b,D0+'/st/c_%.5f'%Hn); c=n.cone(hh[...,0],Hn); print('  H %.5f P %.5f beta %.8e min rho_c %.6f P(1-<a>) %.6f'%(Hn,2*Hn,b[0],rmin(n,hh[...,0],Hn),2*Hn*(1-c['am'])),flush=True); past.append((Hn,n,hh[...,0],b[0]))
        if len(n.tr)<=3: dH=min(dH*1.4,.3)
