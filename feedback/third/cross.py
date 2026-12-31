"""independent check: center field of a twom solution put into dn.py (other equations, other march, other cone matching); mass flux relation on C from the marched metric. args: files"""
from twom import *
def center_tau(f):
    s,u=loadm(f); K=s.K; H=u[-1]; n=512; sg=np.arange(n)/n; A=np.c_[np.cos(np.outer(sg,s.w)),np.sin(np.outer(sg,s.w))]@u[s.iA]
    # sigma -> tau: |u|/r_C=Z, dZ/dt=Z-2N, tau=t-log Z
    v=2*np.pi*np.arange(K); N=s.Ev@u[s.iN]; Z=np.linalg.solve(s.DE/H-np.eye(s.nt),-2*N); lz=s.PE@np.log(Z); E=lambda x:np.c_[np.cos(np.outer(x,v)),np.sin(np.outer(x,v[1:]))]; j=np.arange(len(s.mp)); w=np.where(j==0,1.,2.)
    tf=lambda x:x-np.real(np.exp(2j*np.pi*np.outer(x,j))@(w*s.mp)); T=sg.copy()
    for _ in range(3000): T=T+.3*(sg-(tf(T)-E(T)@lz/H))
    e=abs(sg-(tf(T)-E(T)@lz/H)).max(); O=np.c_[np.cos(np.outer(T,s.w)),np.sin(np.outer(T,s.w))]@u[s.iA]; return sg,O,H,e
if __name__=='__main__':
    np.set_printoptions(precision=2,linewidth=180)
    for f in sys.argv[1:]:
        sg,O,H,e=center_tau(f); print(f,'P',2*H,'map error %.0e'%e)
        for K,nt,cfl,ym in ((24,96,1.2,.25),(32,128,1.2,.25),(32,192,.8,.25),(32,192,.8,.4)):
            d=DN(K,nt,ymatch=ym,oC=20,cfl=cfl); c=np.r_[2/512*np.cos(np.outer(d.w,sg))@O,2/512*np.sin(np.outer(d.w,sg))@O]; U=np.r_[c,np.log(H)]
            try: w1,w2=d.lines(c,H)
            except FloatingPointError: print('  nocone',K); continue
            r=np.random.default_rng(1); n=r.standard_normal(2*K)*np.tile(np.exp(-.4*np.arange(K)),2); n*=.03*np.linalg.norm(c)/np.linalg.norm(n); R,inf=d.res(np.c_[U,U+np.r_[n,0],U+np.r_[0*c,1e-3]],w1,w2); q=inf[0]; Y=d.march(c[:,None],np.array([H]),[w2])[0][...,0]; X=Y[0]; b=Y[4]+(Y[3]-Y[4])*(q['XC']-X)/X; am=Y[3]/b-1
            print('  K %d nt %d ym %.2f: residual %.1e ; with 3%% error in the center field %.1e, with 0.1%% error in P %.1e ; <a> %.7f ; a on C from the marched metric minus a from the mass flux equation: max %.1e'%(K,nt,ym,*np.linalg.norm(R,axis=0),q['am'],abs(am-q['a']).max()),flush=True)
