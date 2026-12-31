"""Leading mode at t0 in the core: N, and N modulo the shift mode (change of the label of C). Prints b(x0)/e, the best multiple c of the shift, and the core range of N/(e x/x0) before and after."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../cone_uniform'); from imgN import *
def shift(s,i):
    """psi of the shift at phase i up to a time factor: derivative of h along r at fixed... h_t + x h_x (label derivative at fixed r)"""
    x=s.x; hx=s.o.D@s.hs[i]; return s.f[i]+x*hx
def vec(c,i): 
    s=c.s; v=shift(s,i); return v
if __name__=='__main__':
    for key in sys.argv[1].split(','):
        c=CN(key); s=c.s
        for d in [float(q) for q in sys.argv[2].split(',')]:
            i=c.ph(d); c.setN(i); x0=1.7*c.rc[i]; Q=c.map(i); w,V=np.linalg.eig(Q); r=V[:,w.real.argmax()].real; v=vec(c,i)
            k=(c.map(i)@v)*abs(c.w[0]); k-=k@np.zeros(len(k)); dv=c.T@v; dk=c.T@k; mu=dk@dv/(dv@dv); res=abs(dk-mu*dv).max()/abs(dk).max()
            N=c.Nop@r; m=c.J@N; sg=np.sign(s.mean@N); N*=sg; m*=sg; E=c.s.o.ev(np.array([x0]))[0]; e=E@m; m/=e; N/=e
            Ns=c.Nop@v; ms=c.J@Ns; es=E@ms; xs=c.xs; ev=c.ev; o=xs<x0; y=xs[o]/x0
            b0=c.s.o.ev(np.geomspace(x0,1,400))@((s.G[i]/s.B[i])*m); lg=np.linspace(np.log(x0),0,400); b=-np.trapezoid(b0,lg)
            def rng(cc): 
                ee=1-cc*es; q=(ev@(N-cc*Ns))[o]/y/ee; return q.min(),q.max()
            cs=np.linspace(-30,30,6001)/abs(ev@Ns)[o].max(); best=min(cs,key=lambda cc:max(abs(np.array(rng(cc)))) if 1-cc*es>0 else 1e9)
            pc=-(s.f[i]@s.o.A[np.argmin(abs(s.x))]) if 0 else 0
            print('sol %s H %.3f d %.2f x0 %.4f | shift rate %.4f (1-kap %.4f) res %.1e | b(x0)/e %.2f m_max/e %.2f mC/e %.2f | core N/(e x/x0): %.3f %.3f | mod shift: %.3f %.3f | shift m(x0)/max|m_core| %.3f, c*max %.2f'%(key,c.H,d,x0,np.log(abs(mu))/c.H,1-s.kap,res,b,m.max(),c.J[-1]@N if 0 else m[np.argmax(s.x)],*rng(0),*rng(best),es/abs(ev@ms)[o].max(),best*abs(ev@Ns)[o].max()),flush=True)
