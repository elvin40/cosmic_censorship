"""Leading eigenvector along the half period: sign structure of tau=delta theta, m=delta log(1+a) (fixed r, fixed label of C), N=d(x m)/dx.
Prints outermost sign change of tau, m, N at each phase, and the core radius X_eff|u|/2 from the background. usage: NAME M NE K EPS"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../amplitude_branch'); from common import *
def Rm(s,i):
    """matrix psi -> delta log(1+a)(x) = Gamma(x) - mean_g(0,x) Gamma"""
    G=s.Gam(i); W=s.o.A@(s.G[i][:,None]*G); return G-W/s.B[i][:,None]
def uclock(s):
    """z(t)=|u|/r_C, u = central proper time to the tip: d|u|/dt=-2*r_C*B(0)... normalized: du along the center: dr/du=-B(0)/2 at x=0 per unit bbar=1; |u|=int_t^inf r_C*2(1/2)... see report"""
    from scipy.integrate import cumulative_trapezoid as ct
    # ingoing ray: dx/dt=x-B(x); at the center proper time element du = 2*B(0)*r_C dt  (flat check: B=1, a=0, r_C=e^{-t}, |u|=2 r_C)
    b=2*s.B[:,0]*np.exp(-s.ts); I=ct(b,s.ts,initial=0); tot=I[-1]/(1-np.exp(-s.H)); return (tot-I)*np.exp(s.ts)
def last(x,f):
    j=np.where(np.sign(f[1:])*np.sign(f[:-1])<0)[0]; return 0. if len(j)==0 else x[j[-1]]+(x[j[-1]+1]-x[j[-1]])*f[j[-1]]/(f[j[-1]]-f[j[-1]+1])
if __name__=='__main__':
    nm=sys.argv[1]; m,ne,k=map(int,sys.argv[2:5]); s=BG(nm,m,ne,k,float(sys.argv[5])); n=s.m
    E,M=s.maps(1.); w,V=np.linalg.eig(M); o=np.argsort(-abs(w)); w=w[o]; r=V[:,o[0]].real; print(nm,'H %.3f 1-kap %.4f'%(s.H,1-s.kap),fmt(w[:4],s.H)); z=uclock(s); xf=np.geomspace(.004,1,500); ev=s.o.ev(xf); j=0
    for i in range(n):
        if i%(n//24)==0:
            t=ev@s.Th@r; mm=Rm(s,i)@r; q=ev@mm; sg=np.sign(q[-1]); mu=ev@(1-s.B[i]/s.G[i]); xm=xf*q*sg; N=np.gradient(xm,xf)
            print('ph %.3f aC %.2f thC %+.2f |u|/2rC %.3f | last zero tau %.3f  m %.3f  N %.3f | m sign %+d  q_C/|m|max %.3f | min N/max N outside node %.3f | max mu %.3f at %.3f'%(i/n,s.a[i],s.th[i][-1],z[i]/2,last(xf,t),last(xf,q),last(xf,N),sg,abs(q[-1])/abs(q).max(),N[xf>last(xf,q)*1.02].min()/N.max(),mu.max(),xf[mu.argmax()]))
        r=E[i]@r; r/=abs(r).max()
