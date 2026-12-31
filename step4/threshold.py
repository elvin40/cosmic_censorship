"""Half-echo map of l >= 2 linear perturbations on the threshold (Choptuik) solution. Background: ../feedback/delay_direction (read only).
Equations of modes.py with d/dT; x = r/r_c(u). phi -> -phi is included in the map. Compare Martin-Garcia & Gundlach, Table I.
Usage: threshold.py tag M CF filter_strength filter_order"""
import sys,os; sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../feedback/delay_direction',H+'/../feedback']
os.chdir(H+'/../feedback/delay_direction')
from spectrum import *
from evo import step
sys.path.insert(0,H); from modes import C as Ch, Lg
import scipy.linalg as sl
tag,M=sys.argv[1],int(sys.argv[2]); CF=float(sys.argv[3])
y=np.cos(2*np.pi*np.arange(M)/(2*M-1)); x=(y+1)/2; inv=np.linalg.inv(Ch.chebvander(y,M-1)); D=Ch.chebval(y,Ch.chebder(np.eye(M))).T@inv*2
tq,wq=Lg.leggauss(M+20); tq=(tq+1)/2; wq=wq/2; Id=np.eye(M); d=np.diag; Z=0*Id
I=lambda m:sum(w*t**(m-1)*Ch.chebvander(2*x*t-1,M-1) for t,w in zip(tq,wq))@inv
E=lambda a:a*Id+x[:,None]*D
class Sys:
    def __init__(s,l):
        s.l=l; s.I0,s.I1,s.I2=I(l-1),I(l+1),I(l+2); s.Ki=np.linalg.inv(E(l+1)); s.P=np.hstack([Id,Z]); s.Q=np.hstack([Z,Id])
    def polar(s,T,g,gb,a):
        l=s.l; L=l*(l+1); P,Q=s.P,s.Q; m=lambda v,A:v[:,None]*A
        B=s.I1@m(T,E(l)@P); R=m(2*x,E(l-1)@B)-(1-L/2)*E(l)@Q+m(4*x*T,P); W=m(g,s.I2@R); U=s.I0@W
        F=m((2+L)*g*x,B)+m(L*(L-2)/4*g,Q)-L/2*(4*U+W); N=s.I1@F; ga=(gb-1)/x; Ga=(g-1)/x
        p=((2*l+2)*D+m(x,D@D))@P+E(l+2)@m(ga,E(l)@P)-L*m(Ga,P)+E(l+2)@m(T,N)+L*m(T,U)
        q=m(1/x,.5*E(l+1)@m(gb,E(l)@Q)+m(2*g*x,B)-2*U-W)
        return np.vstack([s.Ki@p/2-a*E(l)@P,s.Ki@q-a*E(l)@Q])
    def axial(s,T,g,gb,a):
        l=s.l; L=l*(l+1); ga=(gb-1)/x; K=E(l+1)
        A=(2*l+2)*D+x[:,None]*(D@D)+E(l+1)@(ga[:,None]*K)-d((L*(g-1)-3*(g-gb))/x)
        return s.Ki@A/2-a*E(l)
B,S=bgrun(tag,128)
VT=np.linalg.inv(inv); Fl=lambda dt:VT@(np.exp(-SG*dt*(np.arange(M)/(M-1))**PO)[:,None]*inv)   # spectral filter, strength SG per unit tau, order PO
SG=float(sys.argv[4]); PO=int(sys.argv[5])
for T0 in ((4.3,5.0)):
    Cb,h,R,u,Tb=state(B,S,T0,64); o=Cb.o; Ev=o.ev(np.eye(64),x); Ls=(2,3,4,5,6); sy={l:Sys(l) for l in Ls}
    X={(l,k):np.eye(2*M if k=='polar' else M) for l in Ls for k in ('polar','axial')}
    def co(h):
        b,g,gb=o.geo(h); return Ev@b,Ev@g,Ev@gb,gb[-1]/2
    Tend=Tb+HE; t=Tb
    while t<Tend-1e-12:
        dt=CF/M**2; rate=R/(B.us-u); dt=min(dt,(Tend-t)/rate)
        h1,Rn,du=step(o,h,R,dt); hm=(h+h1)/2+dt/8*(o.rhs(h)[0]-o.rhs(h1)[0])   # cubic Hermite midpoint
        c0,cm,c1=co(h),co(hm),co(h1)
        for (l,k),Y in X.items():
            f=getattr(sy[l],k); A0,Am,A1=f(*c0),f(*cm),f(*c1)
            q1=A0@Y; q2=Am@(Y+dt/2*q1); q3=Am@(Y+dt/2*q2); q4=A1@(Y+dt*q3); n=len(Y)//M; X[l,k]=np.kron(np.eye(n),Fl(dt))@(Y+dt/6*(q1+2*q2+2*q3+q4))
        h,R,u=h1,Rn,u+du; t=-np.log(B.us-u)
    for (l,k),Y in X.items():
        if k=='polar': Y=np.vstack([-Y[:M],Y[M:]])
        # Smooth modes: iterate the half-echo map on smooth low-degree data and fit a 2-step (complex pair) recurrence to low Chebyshev coefficients.
        # The full matrix also has spurious rough cone modes whose eigenvalues depend on M; smooth data do not excite them before round-off/truncation error grows.
        n=len(Y)//M; rng=np.random.default_rng(1); v=np.concatenate([Ch.chebvander(y,3)@rng.normal(size=4) for _ in range(n)]); low=lambda v:np.concatenate([(inv@v[i*M:(i+1)*M])[:6] for i in range(n)])
        seq=[v]; out=[]
        for j in range(12): seq.append(Y@seq[-1])
        for j in range(1,10):
            A=np.stack([low(seq[j+1]),low(seq[j])],1); c,res,_,_=np.linalg.lstsq(A,low(seq[j+2]),rcond=None); z=np.roots([1,-c[0],-c[1]]); z=z[np.argmax(abs(z))]
            err=np.linalg.norm(A@c-low(seq[j+2]))/np.linalg.norm(low(seq[j+2])); out.append(f'{np.log(abs(z))/HE:+.3f}({abs(np.angle(z))/2/np.pi:.3f};{err:.0e})')
        print(tag,'M',M,'T0 %.2f'%Tb,k,'l',l,'rate(arg/2pi;misfit) by iteration:',' '.join(out),flush=True)
