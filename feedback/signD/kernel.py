"""Positivity tests (approach 1). (a) V_z written for the variable q=mdot/x in the gauge of the cone (t=-log r_C): V'=mdot o resolvent o Gamma, hat functions in (t,xi). Fraction of negative entries, weighted by size; same for the part without return (Volterra) and for the returning part.
(b) spectral test: a compact operator that maps a closed cone with dense span into itself has its spectral radius as an eigenvalue. So a dominant nonreal pair excludes every such cone. Also max |kappa| on |z|=const must be at z>0 if all terms z^-n are positive.
(c) sign of d_xi(p/x) at the cone: theta0^2(1+a)-3a."""
from core import *
def ops(b,t):
    """mdx: W->mdot/x ; Gm: mdot/x -> W-forcing (copied from barrier/gen.py L)"""
    c=b.co(t); x,e=b.x,b.e; tq=b.E1; thd=x[:,None]*tq; Gd=b.C@((2*c['tx']*e)[:,None]*thd); lgb=b.C@((e*c['g'])[:,None]*Gd)/(b.xs*c['gb'])[:,None]; lgb[0]=0
    mdx=(1+c['m'])[:,None]*(Gd-lgb)/b.xs[:,None]; mdx[0]=0; I=np.eye(len(x)); Rd=b.T; gd=-(e*c['gam'])[:,None]*Rd; rd=c['gam'][:,None]*Rd; pd=gd*c['mx'][:,None]+c['gam'][:,None]*I
    return mdx,b.D@(c['th'][:,None]*pd-c['w'][:,None]*rd)
def hats(xi,h,X): k=np.arange(int(X/h)+1)*h; return np.array([np.interp(xi,k,np.eye(len(k))[j],right=0) for j in range(len(k)-1)]).T,k[:-1]
def run(nm,d,h,cf):
    b=make(nm,10.,d); S=setup(b,0.); n,dt=S['n'],S['dt']; B,kn=hats(b.G.xi,h,5.); m=B.shape[1]; O=[ops(b,b.t0+j*dt) for j in range(n+1)]; err=max(abs(O[j][1]@O[j][0]-S['M'][j]).max()/abs(S['M'][j]).max() for j in (0,n//2)); ix=[int(round(k/d)) for k in kn][1:]
    ce=CE(b)[0]; c=cf*ce; z=np.exp(c*b.H); N=S['N']; K=(n+1)*m; F=np.zeros((n+1,N,K))
    for k in range(n+1): F[k][:,k*m:(k+1)*m]=O[k][1]@B
    st=lambda y,j:S['A'][j]@(y+dt/2*F[j])+dt/2*F[j+1]
    def sweep(y):
        o=[]
        for j in range(n+1):
            o.append(np.exp(-c*j*dt)*(O[j][0]@y)[ix]); y=st(y,j) if j<n else y
        return np.array(o),y
    A0,y=sweep(np.zeros((N,K))); y0=np.linalg.solve(z*np.eye(N)-S['P0'],S['sg']*y); A1,_=sweep(y0); w=np.repeat(np.exp(c*np.arange(n+1)*dt),m); A0=A0*w; A1=A1*w; neg=lambda A:float(-A[A<0].sum()/abs(A).sum())
    return '%-13s d=%.3f c=%.2f factor check %.0e | negative weight: total %.3f, no return %.3f, returning part %.3f'%(nm,d,c,err,neg(A0+A1),neg(A0),neg(A1))
if __name__=='__main__':
    for nm in ('path 0.3','path 0.6','path 0.8','path 1','rough 8','css 0.3333333333','css 0.57613','css 0.69688'):
        for d,h in ((.05,.5),(.05,.25)): print(run(nm,d,h,1.05),flush=True)
        b=make(nm,10.,.05); j=[]
        for k in range(48): c=b.co(b.t0+k*b.H/48); j.append(c['th'][-1]**2*(1+c['a'])-3*c['a'])
        print('   (c) theta0^2(1+a)-3a on the cone: min %.3f max %.3f'%(min(j),max(j)))
    for nm,c in (('css 0.69688',1.254),('rough 16',1.0),('rough 8',.95),('path 1',1.088)):
        for d,D in ((.05,.13),(.035,.1)):
            v=V(make(nm,10.,d),0.,D)
            for al in (0.,np.pi/8,np.pi/4): k=np.linalg.eigvals(v.square(v.mat(c,al))); k=k[np.argsort(-abs(k))][:3]; print('(b)',nm,d,'c=%.3f arg z=%.2f'%(c,al),np.round(k,3),'max |kappa| %.3f'%abs(k[0]),flush=True)
