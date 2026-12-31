"""Sign changes on (0,cone) of the leading right vectors and left functionals, three smooth interiors. Left functional is written as a density against d(delta h)/dx: l(v)=int L(x) v'(x) dx, defined modulo constants (l(1)=0)."""
from css576 import *
def sc(v,tol=1e-3): s=np.sign(v[abs(v)>tol*abs(v).max()]); return int((np.diff(s)!=0).sum())
def quad(o): return o.J[-1]                        # int_0^1
def left(o,P,lam):                                 # left eigenvector, as L(x)= functional applied to the step function limit: solve l=L.(W D)
    w,V=np.linalg.eig(P.T); l=V[:,np.argmin(abs(w-lam))].real; return l
def smoothstep(o,l,s,e=.03): return l@(0.5*(1+np.tanh((o.x-s)/e)))    # l(step at s) = L(s) smoothed
def show(o,P,lams,name):
    w,V=np.linalg.eig(P); xs=np.linspace(.08,.92,60)
    for lam in lams:
        v=V[:,np.argmin(abs(w-lam))].real; l=left(o,P,lam); L=np.array([smoothstep(o,l,s) for s in xs]); i=(o.x>1e-9)
        print('  %s eigenvalue %.4f: sign changes of dh %d, dh_x %d, dh_xx %d; left density L(x) %d, l(1)/|l| %.1e'%(name,w[np.argmin(abs(w-lam))].real,sc(v),sc(o.D@v),sc((o.D@o.D@v)[1:-1],1e-2),sc(L,1e-2),l.sum()/abs(l).sum()))
if __name__=='__main__':
    for N in (48,64):
        o=Ops(N); print('N',N)
        for k2 in (1/3,.57613):
            h,_,_=newton(o,guess(k2,o)); k,a,K=lin(o,h,np.eye(N),(1,1,1)); show(o,K/-a,(1.064,1.) if k2>.5 else (1.,),'k2=%.3f'%k2)
    from spectrum import bgrun,hmap,HE
    for tag in ('200_0.35_3.0','200_0.6_3.5'):
        B,S=bgrun(tag,128)
        for T in np.arange(4.,4.+HE*.99,HE/6):
            P,C,h,R,u,Tb=hmap(B,S,T,64); o=C.o; k,a=o.rhs(h); du_h=(k+a*0)/R; ht=k/R-o.x*(o.D@h)*(a/R)       # d_u at fixed r: remove grid motion
            print(tag,'T %.2f'%Tb,'background: sign changes of h_x %d, d_u h %d, d_u h_x %d'%(sc(o.D@h),sc(ht),sc(o.D@ht))); w=np.linalg.eigvals(P); show(o,P,(w[np.argmax(abs(w))].real,np.exp(HE)),'threshold')
