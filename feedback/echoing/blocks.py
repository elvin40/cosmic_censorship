"""Known smooth backgrounds: control, n=1..4, threshold (6 phases, 2 resolutions).
(a) a1=<h^,S>/N(h^) in the norm Q (from the weak theorem) and in w=x(1-x); (b) half-echo block test g=<e,Pe>, tau=|(Pe)_perp|, sig=|(P*e)_perp|, p=|P_perp|, all modulo translation;
 norm-only closing (g-p)^2>4 tau sig, forced multiplier g-sig*kappa; (c) best circular cone margin; (d) angle of the growing mode to the amplitude h and to D=h-(1-x)h_x (weak growing mode)."""
import sys,os; sys.path[:0]=[os.path.abspath('../amplitude_cone'),os.path.abspath('../review_structural')]
from ac import *; from t5 import bode,ZK; import rs as _rs
_f0=_rs.factor
def qfac(o):                                     # rows with |S f|^2=2Q[f,f]
    x=o.x; s,ws=np.polynomial.laguerre.laggauss(24); T=(o.ev(np.eye(o.N),YQ)@(np.eye(o.N)-o.A)); R=[]
    for a,b in zip(s/2,ws/2*np.exp(s)): R.append(np.sqrt(2*b*WQ)[:,None]*(T@o.ev(np.eye(o.N),1-(1-x)*np.exp(-a))))
    N=np.vstack(R); return np.linalg.qr(N,mode='r')
_c={}
def fac(o,w):
    if isinstance(w,str): return _c.setdefault(o.N,qfac(o))
    return _f0(o,w)
_rs.factor=fac
import ac; ac.factor=fac
CSG=np.arange(.1,.96,.02); TS=np.geomspace(1,20000,120)
def a1of(o,h,w,quot=True):
    T,M,S,f=ops(o,h); F=fac(o,w); v=F@hu_(o,h); a,b=F@h,F@S; r=lambda y:y-v*(v@y)/(v@v); return (r(a)@r(b))/(r(a)@r(a)),(a@b)/(a@a)
def row(nm,o,P,h0,h1,deg):
    out=[]
    for wn,w in (('Q','Q'),('x(1-x)',YQ*(1-YQ)),('x^2(1-x)',YQ**2*(1-YQ))):
        a,l,Y,X,e=setup(o,P,h0,h1,deg,w); A=X.T@Y                         # start axis a, image axis e; h1=h0 for a period map
        a_=X.T@e; g=a@A@a; I=np.eye(len(a))-np.outer(a,a); tau=np.linalg.norm(I@A@a); sig=np.linalg.norm(I@A.T@a); p=np.linalg.norm(I@A@I,2); disc=(g-p)**2-4*tau*sig
        kap=((g-p)-np.sqrt(disc))/(2*sig) if disc>0 and g>p else np.nan; m,R=np.linalg.eig(A); i=np.argmax(abs(m)); r=np.real(R[:,i]); F=fac(o,w)
        ang=lambda q:np.degrees(np.arccos(min(1,abs(r@q)/np.linalg.norm(r)/np.linalg.norm(q)))); v=F@hu_(o,h0); pr=lambda y:X.T@(lambda z:z-v*(v@z)/(v@v))(F@y); D=h0-(1-o.x)*(o.D@h0)
        out.append('  %-8s a1 %+.3f g %.2f tau %.2f sig %.2f p %.2f (g-p)^2/4tau.sig %.2f forced %.2f | cone %+.3f | angle mode-h %.0f mode-D %.0f | top %.2f'%(wn,a1of(o,h0,w)[0],g,tau,sig,p,(g-p)*abs(g-p)/(4*tau*sig),g-sig*kap,max(cone(a,l,Y,CSG,TS))[0],ang(pr(h0)),ang(pr(D)),m[i].real))
    print(nm+'\n'+'\n'.join(out),flush=True)
if __name__=='__main__':
    for n in range(5):
        for M,deg in ((48,16),(72,28)): o=Ops(M); h,_=bode(ZK[n],o); T,Mm,S,f=ops(o,h); row('n %d M %d'%(n,M),o,sl.expm((T+Mm)*HE*1.0),h,h,deg)
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in 4.0+np.arange(6)*HE/6:
        for M,deg in ((64,20),(96,32)): K=kit(B,St,T,M); row('threshold T %.2f M %d'%(K['T'],M),K['o'],K['P'],K['h'],-state(B,St,K['T']+HE,M)[1],deg)
