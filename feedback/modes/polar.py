"""Polar system on the cones u=const in scaled null variables (|u|=1, s in [0,1]); unknown F=r*dphi, X=r*J; B,y,u,V from equations along the cone.
s B'=be B+n(sF'-be F); s y'=-be y+2n(sF'-be F)-4be B-(1-L/2)(sX'-be X)+4 be n F; s u'=(1+be)u+(q/2)y; s V'=(1-be)V+(q/2)((2+L)B+L(L-2)X/4)-2L be u-(L/4)q y
F_t=(1-s)F'+p0 F+int_0 [-(q/4)(L+mh)F+((2be-1)Vn+sV'n+V s n'-be V n)/2+(L/2)be n u]/s^2 ; X_t=(1-s)X'+p0 X+int_0 [-(q/4)mh X+qB-2be u-(q/2)y]/s^2 .  t=mu*sg.
Background: q=4/rho^2, be=1-xi w2/mu, be n=xi w4/mu (sign and branch checked below). Rates per unit of -log r_C: log|z|/(2 pi mu p0)."""
import guard
from base import *
import scipy.linalg as sl
def bg(sg,s):
    s=np.atleast_1d(s).astype(float); T=-(2-s)/2; xi=np.minimum(s/2/-T,1); tau=sg-np.log(-T)/mu
    a,b,Bm=ev(C[0],tau,xi),ev(C[1],tau,xi),-ev(C[1],tau,-xi); q=mu+xi*(a-b-Bm)/2; w4,w4p=ev(C[3],tau,xi),-ev(C[3],tau,-xi)
    return dict(rho=mu/q,q=4*(q/mu)**2,mh=1-(mu-xi*Bm)*(mu-xi*b)/q**2,bm=1-xi*b/mu,bp=1-xi*Bm/mu,nm=xi*w4/mu,np=xi*w4p/mu)
class Sys:
    def __init__(a,n=36):
        x=np.cos(np.pi*(np.arange(n)+.5)/n)[::-1]; a.n=n; a.s=s=(x+1)/2; V=Ch.chebvander(x,n-1); a.D=np.array([Ch.chebval(x,Ch.chebder(c)*2) if i else 0*x for i,c in enumerate(np.eye(n))]).T@np.linalg.inv(V); a.V=V
        J=np.array([Ch.chebval(x,Ch.chebint(c,lbnd=-1)/2) for c in np.eye(n)]).T@np.linalg.inv(V); a.I=J
        a.th=a.s[:,None]*a.D                                      # s d/ds
    def gen(a,sg,l,kind='polar',p0=None):
        s=a.s; n=a.n; I=np.eye(n); L=l*(l+1); g=bg(sg,s); q,mh,be,bn=g['q'],g['mh'],g[BR[0]],g[BR[1]]; nn=bn/be; d=lambda v:np.diag(v); k=l+1
        # all fields = s^k * (nodal values)
        th=a.th; Tk=th+k*I; Fint=lambda R:np.linalg.solve(th+(k-1)*I,I)@R if k-1>0 else 0     # int_0 s^(k-2) f ds = s^(k-1) g, theta g+(k-1) g=f
        # Phi=s^(k-1) g must be s^k*regular together with transport: (1-s)F' = (1-s)(s^(k-1))(theta+k)f ; total/s
        S1=d(1/s); tr=S1@d(1-s)@Tk+p0*I
        if kind!='polar': kap={'test':1,'axial':-3}[kind]; return tr+S1@Fint(d(-q/4*(L+kap*mh)))
        Z=0*I; F=np.hstack([I,Z]); X=np.hstack([Z,I]); TF,TX=Tk@F,Tk@X; dn=th@nn; b_=d(be); N_=d(nn); Q=d(q)
        B=np.linalg.solve(Tk-b_,N_@(TF-b_@F)); y=np.linalg.solve(Tk+b_,2*N_@(TF-b_@F)-4*b_@B-(1-L/2)*(TX-b_@X)+4*b_@N_@F)
        u=np.linalg.solve(Tk-I-b_,Q@y/2); RV=Q/2@((2+L)*B+L*(L-2)/4*X)-2*L*b_@u-L/4*Q@y; V=np.linalg.solve(Tk-I+b_,RV); sV=RV+(I-b_)@V
        sF=-d(q/4*(L+mh))@F+.5*(d((2*be-1)*nn)@V+N_@sV+d(dn)@V-d(be*nn)@V)+L/2*b_@N_@u; sX=-d(q/4*mh)@X+Q@B-2*b_@u-Q@y/2
        return np.vstack([tr@F+S1@Fint(sF),tr@X+S1@Fint(sX)])
    def rates(a,l,kind='polar',steps=60,top=8):
        n=a.n*(2 if kind=='polar' else 1); Y=np.eye(n); h=2*np.pi/steps
        for i in range(steps): A1,A2=[a.gen((i+.5+e)*h,l,kind,P0)*mu for e in (-np.sqrt(3)/6,np.sqrt(3)/6)]; Y=sl.expm(h/2*(A1+A2)+np.sqrt(3)/12*h*h*(A2@A1-A1@A2))@Y
        if kind=='polar': Y[:a.n]*=-1
        w,v=np.linalg.eig(Y); i=np.argsort(-abs(w)); Vi=np.linalg.inv(a.V); out=[]
        for j in i:
            c=abs((Vi@v[:,j].reshape(-1,a.n).T)); tail=c[-a.n//4:].max()/c.max()
            if w[j].imag>=-1e-12 and tail<1e-3: out.append((round(np.log(abs(w[j]))/K,4),round(abs(np.angle(w[j]))/np.pi,3),'%.0e'%tail))
        return out[:top]
K=1.7227262011139107; P0=K/(2*np.pi*mu); BR=('bm','nm')
if __name__=='__main__':
    # branch test: s be'=be^2-be-2 be s rho'/rho-(be n)^2
    z=Sys(50); 
    for b in ('bm','bp'):
        for nn in ('nm','np'):
            e=0
            for sg in (0,1,2.5): g=bg(sg,z.s); e=max(e,abs(z.th@g[b]-(g[b]**2-g[b]-2*g[b]*(z.th@g['rho'])/g['rho']-g[nn]**2)).max())
            print(b,nn,'%.1e'%e)
            if e<1e-5: BR=(b,nn)
    print('branch',BR,'P0',P0)
    for kind,ls in (('test',(1,2,3)),('axial',(2,3)),('polar',(2,3,4))):
        for l in ls:
            for n in (30,40): print(kind,l,n,Sys(n).rates(l,kind),flush=True)
