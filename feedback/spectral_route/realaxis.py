"""Determinant of the half-period map (full period for drift) on the real axis, two labels; pairing of E_tr with its adjoint mode; trace T1.
d_C(z)=det(1-S_C/z), d_0(z)=det(1-S_0/z) (label of C, of the center; constants removed). Theorem: d_0(z)(z-z_sh)=d_C(z)(z-z_E), z_sh=s e^{(1-k)H}, z_E=s e^{H}, s=-1 for zero drift, +1 for drift.
usage: realaxis.py s1 loops K13 s2A ..."""
import os,sys; os.environ.setdefault('OMP_NUM_THREADS','3'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','3'); sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../cone_from_equation',D+'/../domination',D+'/../ladder']
import numpy as np; from scipy.linalg import expm
g3=np.sqrt(3)/6
def gen(o,h):
    J=o.rhs(h,True)[1]; th,G,B=o.fields(h); a=G/B-1; n=o.nx; Th=np.eye(n)-o.A; V=B*(h@o.D.T)+(G-B)*th*o.xi; q=(a*B)*o.xi**2; q[:,0]=q[:,1]; Jc=np.empty_like(J)
    for i in range(len(h)):
        Ga=o.I@((2*th[i]*o.xi)[:,None]*Th); m=Ga-(o.A@(G[i][:,None]*Ga))/B[i][:,None]; Jc[i]=J[i]+np.outer(V[i],o.I[-1]@(((1+a[i])*o.xi)[:,None]*m))
    r=lambda J:J[:,1:,1:]-J[:,:1,1:]; return r(J),r(Jc),V,a[:,-1],3*(a[:,-1]+q@o.I[-1]),B,((1+a)*th**2-a)[:,1:].min(1)
def flow(o,at,H,n):
    M=[np.eye(o.nx-1)]*2; aC=[];T=[];mn=[]
    for i in range(n):
        R=gen(o,at((i+np.array([.5-g3,.5+g3]))/n)); dt=H/n; aC+=list(R[3]); T+=list(R[4]); mn+=list(R[6])
        for l in (0,1): a,b=R[l]; M[l]=expm(dt/2*(a+b)+np.sqrt(3)/12*dt*dt*(b@a-a@b))@M[l]
    return M,np.mean(aC),np.mean(T),min(mn)
def report(nm,o,at,H,n,s,exact=True,sg=None):
    M,k,T,mn=flow(o,at,H,n); w=[np.linalg.eig(q) for q in M]; srt=lambda z:z[np.argsort(-abs(z))]; fm=lambda z:' '.join('%.3f%s'%(np.log(abs(q))/H,'c' if abs(q.imag)>1e-6*abs(q) else '-+'[int(q.real>0)]) for q in srt(z)[:12]); print('== %s nx %d n %d H %.4f kappa %.4f T1 %.4f min((1+a)theta^2-a) %.3f'%(nm,o.nx,n,H,k,T,mn)); print('  rates label C     ',fm(w[0][0])); print('  rates label center',fm(w[1][0]))
    lead=np.log(abs(srt(w[0][0])[0]))/H; I=np.eye(len(M[0])); det=lambda q,z:(lambda r:r[0]*np.exp(r[1]))(np.linalg.slogdet(I-q/z))
    for sgn in (-1,1):
        L=np.unique(np.r_[1.0001,1.05,1.25,1.5,2,2.5,3,3.5]); row=[]; tst=[]
        for l in L:
            z=sgn*np.exp(l*H); dC,d0=det(M[0],z),det(M[1],z); dq=dC/(1-s*np.exp((1-k)*H)/z); row.append('%.3g'%dq); tst.append(abs(d0/(1-s*np.exp(H)/z)/dq-1) if l>1.01 else 0)
        print('  d_quot on %s axis at rates'%('negative' if sgn<0 else 'positive'),L,':',' '.join(row),'| identity d_0/(1-z_E/z)=d_C/(1-z_sh/z): max rel. error %.1e'%max(tst))
    if exact:
        zE=s*np.exp(H); W,Vr=w[1]; wl,Vl=np.linalg.eig(M[1].T); i=np.argmin(abs(W-zE)); j=np.argmin(abs(wl-zE)); l=Vl[:,j].real; e=Vr[:,i].real; l=l/(l@e); e0=gen(o,at(np.array([0.])))[2][0]; e0=(e0-e0[0])[1:]; l=l*np.sign(e@e0); p=np.cumsum(l[::-1])[::-1]; big=p[abs(p)>1e-3*abs(p).max()]; lt=srt(w[1][0])[0]; v=Vr[:,np.argmin(abs(W-lt))].real
        print('  E_tr: multiplier error %.1e, |cos(E_tr mode, V)| %.6f; adjoint density in p: sign changes %d, min/max %.3f; l(leading)/(|l||v|) %.1e'%(abs(W[i]/zE-1),abs(e@e0)/np.linalg.norm(e)/np.linalg.norm(e0),(np.diff(np.sign(big))!=0).sum(),p.min()/p.max() if p.max()>-p.min() else p.max()/p.min(),abs(l@v)/np.linalg.norm(l)/np.linalg.norm(v)))
    sys.stdout.flush()
if __name__=='__main__':
    for nm in sys.argv[1:]:
        if nm in('s1','loops'):
            import loops_c as Lc; H=Lc.H
            for g in (Lc.Grid(3,16,200),Lc.Grid(4,18,400)):
                o=g.o; E=np.polynomial.chebyshev.chebvander(2*o.x-1,Lc.nx0-1).T; base=lambda sig:np.real(np.exp(1j*np.pi*np.outer(sig,Lc.kf))@Lc.cf)@E
                def pert(p,a,b):
                    def f(sig): c=Lc.Grid.basis.__get__(type('q',(),dict(tm=np.asarray(sig),o=o))())(p,a,b); return base(sig)+c
                    return f
                if nm=='s1': report(nm,o,base,H,g.n//2,-1); continue
                DD=D+'/../domination/data/'; Z=[('half sol1',lambda s:.5*base(s)),('0.8 sol1',lambda s:.8*base(s)),('loop2',pert(np.load(DD+'loop2.npz')['p'],14,12)),('loop3',pert(np.load(DD+'loop3.npz')['p'],28,12)),('loopb_-1',pert(np.load(D+'/../cone_from_equation/data/loopb_-1.npz')['p'],14,12))]
                for q,f in Z: report(q,o,f,H,g.n//2,-1,False)
        elif nm=='K13':
            import full; from kernel import selfsim; x,th,a,B,sg=selfsim(1/3); r=np.arange(3996); P=np.polynomial.Chebyshev.fit(np.r_[-x[r],x[r]],np.r_[(sg/x)[r],(sg/x)[r]],40,domain=[-1,1]).integ()
            o=full.S(9,3,14,.3,X1=1.); h=P(o.x)-P(0); report(nm,o,lambda s:np.tile(h,(len(s),1)),1.,20,1)
        else:
            import state; n,ne,k,eps=state.GR.get(nm,(400,34,14,.004)); c=state.St(nm,n=max(n,400) if nm[0]!='s' else n,ne=ne,k=k,eps=eps); report(nm,c.s.o,c.at,c.H,c.n,-1 if c.sg0<0 else 1)
