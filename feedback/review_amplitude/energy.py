"""Independent test of dE/dT=2E-G_c^2 (X_T-X)^2 by time evolution. Background: own ODE integration in xi. Linear flow: complex-step linearization of the nonlinear
Bondi right side (evo.py geometry only), matrix exponential in t (background is stationary). X from complex-step variation of phi and m.
E(T) by Gauss quadrature on x with analytic (G^2)_xi. Test of the integrated identity e^{-2T}E(T)-E(0) = -int e^{-2T} flux dT, and spectrum of the flow."""
import sys,json,numpy as np; sys.dont_write_bytecode=True; sys.path.insert(0,'..')
from evo import Ops; from scipy.integrate import solve_ivp; from scipy.linalg import expm
ZK={int(k):float(v) for k,v in json.load(open('../counting/smooth_zeros.json')).items()}
yq,wq=np.polynomial.legendre.leggauss(400); yq,wq=(yq+1)/2,wq/2; yq=yq**1.0
def background(K,o):
    """interpolate w,P,phi in the variable x=R/R_c"""
    q=1-K;k=K**.5; e=1e-6
    f=lambda z,y:[2*K*(1-y[0])+y[1]*y[0]*(y[0]**2/K+2*y[0]-1),-2*q*y[1]-y[1]**2*(1+2*y[0]+y[0]**2/K),y[1],y[1]*y[0]/k]
    Y=e+(q+K)*e*e; s=solve_ivp(f,[e,45/min(1,2*q)],[K*e+(-2*K*K+K*(q+K)+2*K*K)/3*e*e,1/Y,np.log(e)+(q+K)*0+e*(0),k*e],rtol=1e-13,atol=1e-16,method='DOP853',dense_output=True)
    Rc=s.y[2,-1]
    def at(X):
        z=np.full(len(X),1.5); lo,hi=np.full(len(X),e),np.full(len(X),s.t[-1]); T=np.log(X)-Rc*0
        for _ in range(70): z=(lo+hi)/2; m=s.sol(z)[2]-Rc<T; lo=np.where(m,z,lo); hi=np.where(m,hi,z)
        return z,s.sol(z)
    return at,s,k
def setup(n,N=72):
    K=ZK[n]; o=Ops(N); at,s,k=background(K,o); q=1-K; inn=(o.x>0)&(o.x<1-1e-13); h=np.zeros(N); z,y=at(o.x[inn]); h[inn]=y[3]+y[0]/k; h[-1]=s.y[3,-1]+1/k; h[0]=0
    def F(h):                                    # t=-log r_c, r_c=1
        b,g,gb=o.geo(h); return (gb/gb[-1]-o.x)*(o.D@h)+(g-gb)/gb[-1]*b
    def hu(h): b,g,gb=o.geo(h); return .5*gb*(o.D@h)+.5*(g-gb)*b
    ep=1e-30; L=np.array([F(h+1j*ep*e).imag/ep for e in np.eye(N)]).T; res=F(h); res=abs(res-res.mean()).max()
    ev=lambda f,Y:o.ev(np.eye(N),Y)@f
    def Xof(Y):
        E=o.ev(np.eye(N),Y); b,g,gb=o.geo(h); pu=E@(o.A@hu(h)); G_,B_,b_=E@g,E@gb,E@b; A=(B_*b_-pu)/G_
        M=[]
        for e in np.eye(N): _,g1,b1=o.geo(h+1j*ep*e); M.append(E@(-(o.x/2)*(b1/g1)).imag/ep)   # delta m on nodes
        return E@o.A-np.array(M).T/(Y**2*A)[:,None]
    z,y=at(yq); w,P,lR=y[0],y[1],y[2]-s.y[2,-1]; g=(w*(1+P)-K)/(w+K); wz=2*K*(1-w)+P*w*(w*w/K+2*w-1); Pz=-2*q*P-P*P*(1+2*w+w*w/K)
    G2=np.exp(2*lR)*g*g; gz=(wz*(1+P)+w*Pz)/(w+K)-g*wz/(w+K); G2z=2*G2*P+2*np.exp(2*lR)*g*gz
    XQ=Xof(yq); Xc=Xof(np.array([1.])); return dict(K=K,o=o,L=L,h=h,res=res,XQ=XQ,Xc=Xc,G2=G2,G2z=G2z,xix=1/(yq*P),Gc2=(q/(1+K))**2)
def ddx(X,deg=44):                               # weighted polynomial fit: X has a removable singularity at the center
    C=np.polynomial.chebyshev.chebvander(2*yq-1,deg); W=np.sqrt(wq)*yq**2; c=np.linalg.lstsq(C*W[:,None],X*W,rcond=1e-14)[0]; return 2*np.polynomial.chebyshev.chebval(2*yq-1,np.polynomial.chebyshev.chebder(c))
def E(S,f): X=S['XQ']@f; Xx=ddx(X); return .5*np.sum(wq*(S['G2']*Xx**2/S['xix']+S['G2z']*X*X*S['xix']))
if __name__=='__main__':
    CTL=len(sys.argv)>1                             # control: wrong weight G^2/x in place of G^2
    for n in (0,1,2):
        for N in (48,64):
            S=setup(n,N)
            if CTL: S['G2z']=S['G2z']/yq-S['G2']/yq/yq/S['xix']; S['G2']=S['G2']/yq
            o,L=S['o'],S['L']; ev=np.linalg.eigvals(L); ev=ev[(ev.real>.05)&(abs(ev)<4)]
            print('n',n,'N',N,'background residual %.1e'%S['res'],'rates >0.05:',np.round(np.sort_complex(ev)[::-1][:4],5))
            x=o.x; T=1.; m=40; t,wt=np.polynomial.legendre.leggauss(16); t,wt=(t+1)/2*T,wt/2*T
            for nm,f in (('x^2',x**2),('x^3-x^2',x**3-x*x),('sin4x-4x',np.sin(4*x)-4*x),('h+const',S['h'])):
                c=np.array([0.]);Xc=S['Xc']; fl=0
                for a,b in zip(t,wt): v=expm(a*L)@f; fl+=b*np.exp(-2*a)*S['Gc2']*((Xc@(L@v)-Xc@v)[0])**2
                E0,E1=E(S,f),E(S,expm(T*L)@f); print('   %-9s E(0) %+.6e  e^-2E(1) %+.6e  drop %.6e  flux integral %.6e  rel. mismatch %.1e'%(nm,E0,np.exp(-2*T)*E1,E0-np.exp(-2*T)*E1,fl,abs(E0-np.exp(-2*T)*E1-fl)/max(abs(E0),fl)))
            w,V=np.linalg.eig(L); i=np.where((w.real>1.02)&(abs(w.imag)<1e-6)&(w.real<2))[0]
            for j in i: v=V[:,j].real; v=v/abs(v).max(); print('   growing mode %.5f: E = %+.4e (must be < 0); flux relation 2(lam-1)E+Gc^2(lam-1)^2X_c^2 = %.1e'%(w[j].real,E(S,v),2*(w[j].real-1)*E(S,v)+S['Gc2']*(w[j].real-1)**2*(S['Xc']@v)[0]**2))
