"""Exact identities on one cone and their generators, distance to extinct perturbations, central bump. usage ids.py NAME m [ne k]  (NAME s1g = solution 1, elements graded toward C: s1g m J k)"""
import sys,os,resource; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../no_mode']
import numpy as np, lib
def load(nm,m,el):
    if nm!='s1g': return lib.load(nm,m,el)
    F=lib.F; sys.path[:0]=[F+'/return_map',F+'/ladder',F+'/third']; import family,dss
    src=open(F+'/review_return_map/sweep.py').read(); src=src[:src.index("w=np.linalg.eigvals")]; a="full.S(nt,int(sys.argv[3]),int(sys.argv[4]),.05,X1=1.)"; assert a in src
    src=src.replace(a,"__import__('family').E(np.r_[1.,.75,2.**-np.arange(1,int(sys.argv[3])+1),0.],int(sys.argv[4]))"); real=open
    import builtins,io; builtins.open=lambda p,*q,**k: io.StringIO(src+"w=np.linalg.eigvals") if str(p).endswith('review_return_map/sweep.py') else real(p,*q,**k)
    try: return lib.load('s1el',m,el)
    finally: builtins.open=real
if __name__=='__main__':
    nm,m=sys.argv[1],int(sys.argv[2]); b=load(nm,m,tuple(map(int,sys.argv[3:]))); H,ts,a,ze,thC,q,z,E,hs,sg,nx,x,s,Ls=(b[k] for k in('H','ts','a','ze','th','q','z','E','hs','sg','nx','x','s','L')); dt=H/m; kap=b['kap']
    A=s.A; y=s.eC@A; I=np.eye(nx); Th=I-A; X=np.diag(x); mean=y          # mean@f = int_0^1 f dx
    M=lambda f:(mean*f)                                                  # row psi -> int f psi dx
    # test functions: Chebyshev, degree 0..8
    xc=np.minimum(x,1.1); T=np.array([np.polynomial.chebyshev.chebval(2*xc-1,np.eye(9)[j]) for j in range(9)]).T
    print('==',nm,'nx',nx,'m',m,'H %.4f kappa %.4f'%(H,kap)); ea=eb=ec=ed=sc=0
    J=mean@X@Th; Om=A.T@np.diag(mean*x)@Th; Om=Om-Om.T                   # J=int x dtheta dx ; Om(psi1,psi2)
    for i in range(0,m+1,max(1,m//16)):
        th,G,B=s.fields(hs[i][None]); th,B=th[0],B[0]; xi=np.r_[0,1/x[1:]]; f=B*th*xi; f[0]=np.polyfit(x[1:5],f[1:5],3)[-1]; Bz=-x*(A@f)       # B zeta from x(B zeta)_x=-B theta
        r=2*ze[i]*y+2*M(B*th-Bz); ea=max(ea,abs((r-q[i])@T).max()); sc=max(sc,abs(q[i]@T).max()); L=Ls[i]; ed=max(ed,abs((Bz@s.eC)-ze[i]))
        eb=max(eb,abs((J@L-2*J-z[i])@T).max()); F=np.outer(y,z[i])-np.outer(z[i],y); ec=max(ec,abs(T.T@(L.T@Om+Om@L-2*Om-F)@T).max())
    print('(a) q = 2 zeta dphi_C + 2 int B(theta-zeta) psi dx: defect %.1e (size %.1f); zeta_C by quadrature: defect %.1e'%(ea,sc,ed)); print("(b) J' = 2J + dzeta: defect %.1e   (c) omega' = 2 omega - (y1 y2' - y2 y1'): defect %.1e"%(eb,ec))
    P=I.copy(); cum=[I.copy()]
    for e in E: P=e@P; cum.append(P)
    w,V=np.linalg.eig((sg*P).T); k=np.argmax(abs(w)); lam=np.log(abs(w[k]))/H; l=V[:,k].real; h=hs[0]-hs[0,0]
    if nm!='K13':
        # l is a row on nodal values; density l/mean ; L2 norm modulo constants
        if (mean>0).all():
            n2=np.sqrt((l*l/mean).sum()); hm=h-mean@h; print('(d) top rate %.4f. relative L2 distance of h(0) (mod constants) to every extinct perturbation >= %.4f ; l(1) %.1e'%(lam,abs(l@h)/n2/np.sqrt((mean*hm*hm).sum()),abs(l.sum())/abs(l).sum()))
        else: print('(d) top rate %.4f (weights not positive, distance not computed)'%lam)
    # (e) rough data and central bump: response over n basic times
    def resp(psi,n=5):
        d=psi-psi[0]; S=0.; v=[]
        for i in range(n*m+1):
            j=i%m; g=sg**(i//m); v.append((q[j]@d*g,S)); c=max(1.,abs(d).max()/1e3); d=E[j]@d/c; S+=np.log(c)
        return np.array(v)
    dist=1-np.minimum(x,1.); d0=np.where(dist>0,dist,np.min(dist[dist>0])/2)
    tests=[('h',h),('step at x=.9',np.where(x>.9,1.,0.))]+([('(1-x)^%.1f'%al,d0**al) for al in(-.3,-.6,-.9)] if nm in('K13','s1g') else [])+[('central bump exp(-(x/.15)^2)',np.exp(-(x/.15)**2))]
    Ac=np.r_[0,np.cumsum(1+(a[1:]+a[:-1])/2)*dt]; Aint=np.array([Ac[i%m]+(i//m)*Ac[-1] for i in range(5*m+1)])
    for name,psi in tests:
        v=resp(psi); lq=np.log(abs(v[:,0]))+v[:,1]; U=np.sign(v[:,0])*np.exp(lq-lq[0]-Aint)*np.sign(v[0,0]); at=[int(u/dt) for u in(.25,.5,1.,2.,4.)]
        print('(e) %-30s rate over the periods 2-3,3-4,4-5: %.4f %.4f %.4f ; U/U0 at t=.25,.5,1,2,4: %s'%((name,)+tuple((lq[(k+1)*m]-lq[k*m])/H for k in(2,3,4))+(' '.join('%.3g'%U[i] for i in at),)))
    print('rss MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>>20)
