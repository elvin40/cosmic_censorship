"""Second discretization for BARRIER 4.1 / SIGN_D 2.2, 2.4: polynomials in x on [0,1] (Legendre nodes), generator = complex step of the nonlinear equation h_t=(gam-x)h_x+p th.
Only the background values h(t,x) come from the author's march (barrier/gen.py Bg.wt). Prints r1, r2, C_E, G, D at 1.01 G and at c0, z^-k coefficients of log(det(z-P)/det(z-P0))/R^-k, energy identity error."""
import sys,os; sys.dont_write_bytecode=True; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../barrier'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','2')
from cases import make; import numpy as np; from numpy.polynomial import legendre as Lg; from scipy.interpolate import CubicSpline
class Lin:
    def __init__(s,nm,d,N,nq=None):
        s.b=b=make(nm,14.,d); nq=nq or N+24; y,wq=Lg.leggauss(nq); s.x=x=np.r_[(y+1)/2,1.]; s.w=np.r_[wq/2,0]; n=nq+1
        V=Lg.legvander(2*x-1,N); Vi=Lg.legvander(y,nq-1); inv=(Vi*wq[:,None]).T*((2*np.arange(nq)+1)/2)[:,None]                  # values at Gauss nodes -> coefficients
        I=np.array([Lg.legval(2*x-1,Lg.legint(np.eye(nq)[j],lbnd=-1))/2 for j in range(nq)]).T@inv; s.I=np.c_[I,np.zeros(n)]            # int_0^x
        s.V=V; s.dV=np.array([2*Lg.legval(2*x-1,Lg.legder(np.eye(N+1)[j])) if j else 0*x for j in range(N+1)]).T; s.pr=((V[:-1]*wq[:,None]).T*((2*np.arange(N+1)+1)/2)[:,None]); s.N=N
        s.lam=lambda t:s.hc(t)
    def hc(s,t):                                                 # background coefficients at time t
        b=s.b; w=b.wt(t); sp=CubicSpline(b.G.xi,w).antiderivative(); h=sp(np.minimum(-np.log(1-s.x[:-1]),b.G.xi[-1])); return s.pr@h
    def met(s,h):
        x=s.x; th=h-(s.I@h)/x; lg=s.I@(th*th/x); g=np.exp(lg); gb=(s.I@g)/x; m=g/gb-1; gam=gb/gb[-1]; return th,m,gam,gam*m/x
    def gen(s,t):
        c=s.hc(t); h=s.V@c; hx=s.dV@c; th,m,gam,p=s.met(h); N=s.N; F=np.zeros((N+1,N+1)); T=F.copy(); e=1e-30
        for j in range(N+1):
            th1,_,g1,p1=s.met(h+1j*e*s.V[:,j]); F[:,j]=s.pr@(((g1-s.x)*(hx+1j*e*s.dV[:,j])+p1*th1).imag/e)[:-1]; tj=s.V[:,j]-(s.I@s.V[:,j])/s.x; T[:,j]=s.pr@((gam-s.x)*s.dV[:,j]+p*tj)[:-1]
        return F,T,(th,m,gam,p)
    def maps(s,nt):
        H=s.b.H; dt=H/nt; P=[np.eye(s.N+1)]*2; g0=s.gen(s.b.t0); s.M=[]; CE=[]; s.gam0=g0[2][2]
        for k in range(nt):
            gm=s.gen(s.b.t0+(k+.5)*dt); g1=s.gen(s.b.t0+(k+1)*dt); lgt=(np.log(g1[2][2])-np.log(g0[2][2]))/dt; CE.append((1+gm[2][1]+lgt).max()/2)
            for i in (0,1): Y=P[i]; a,b_,c=g0[i],gm[i],g1[i]; k1=a@Y; k2=b_@(Y+dt/2*k1); k3=b_@(Y+dt/2*k2); k4=c@(Y+dt*k3); P[i]=Y+dt/6*(k1+2*k2+2*k3+k4)
            g0=g1
        s.CE=np.mean(CE); return [(-q if s.b.alt else q) for q in P]
if __name__=='__main__':
    for nm in sys.argv[1:]:
        for d,N,nt in ((.05,24,60),(.025,32,110)):
            S=Lin(nm,d,N); P,P0=S.maps(nt); H=S.b.H; a=S.b.amean(); z=np.linalg.eigvals(P); z=z[np.argsort(-abs(z))]; z0=np.linalg.eigvals(P0); th=(S.V-(S.I@S.V)/S.x[:,None])[:,1:]; g=np.sqrt(S.w*S.gam0)[:,None]*th
            R=np.linalg.qr(g)[1]; sv=np.linalg.svd(g@P[1:,1:]@np.linalg.inv(R),compute_uv=False); G=np.log(sv[0]*sv[1])/2/H; c0=1.02*max(S.CE,(1+a)/2,1-a if a>1/3 else 0); D=lambda c:np.exp((np.log(np.exp(c*H)-z+0j)-np.log(np.exp(c*H)-z0+0j)).sum()).real; Rr=np.exp(c0*H)
            print('%-18s d=%.3f N=%d nt=%d <a>=%.4f r1=%.4f arg %.2f r2=%.4f (1-<a>=%.4f) C_E=%.3f G=%.4f D(1.01G)=%.3f c0=%.3f D(c0)=%.4g coefficients k=1..5'%(nm,d,N,nt,a,np.log(abs(z[0]))/H,np.angle(z[0]),np.log(abs(z[1]))/H,1-a,S.CE,G,D(1.01*G),c0,D(c0)),np.round([(-(z/Rr)**k+(z0/Rr)**k).sum().real/k for k in range(1,6)],2),'log s1..3 /H',np.round(np.log(sv[:3])/H,3),flush=True)
