"""Test 3. (a) other axes in the same norm (is the amplitude axis special?), (b) weight (1-x)^p with p=1-<a>, and with the extra factor omega(x) of the weak theorem,
(c) block numbers of P relative to the axis: al=<e1,P e0>, |be|=norm of <e1,P.> on e0-perp, |ga|=norm of P e0 off e1, De=norm of the rest; sufficient: (al-De)^2>4 be ga."""
import sc; from sc import *; from circ import css; from conv import hu_,TS,FC
sc.DEG=20
def omega(y):                                    # omega=int_0^xi K, K(y)=y int_y^1 thbar dx/x, thbar=-log(1-x)/x-1
    X=np.linspace(0,40,40001); x=-np.expm1(-X); th=np.r_[0,X[1:]/x[1:]-1]; f=np.r_[.5,th[1:]*np.exp(-X[1:])/x[1:]]; I=np.r_[0,np.cumsum((f[1:]+f[:-1])/2*np.diff(X))]; K=x*(I[-1]-I); O=np.r_[0,np.cumsum((K[1:]+K[:-1])/2*np.diff(X))]
    if abs(O[-1]-1)>1e-4: raise SystemExit('int K != 1: %g'%O[-1])
    return np.interp(-np.log1p(-y),X,O)
def gramw(o,w): Ev=o.ev(np.eye(o.N),YQ)@o.D; return Ev.T@((WQ*w)[:,None]*Ev)
def blocks(o,N,P,h0,h1,a0,a1):
    u0,u1=hu_(o,h0),hu_(o,h1); Z=reduced(N,[u0]); a=Z.T@N@a0; a/=np.linalg.norm(a); pr=lambda X:X-np.outer(u1,u1@N@X)/(u1@N@u1); PZ=pr(P@Z); x1=pr(a1[:,None])[:,0]; x1/=np.sqrt(x1@N@x1)
    l=x1@N@PZ; G=PZ.T@N@PZ; Y=np.linalg.svd(a[None])[2][1:].T; al=l@a; Pe=PZ@a-al*x1; R=PZ@Y-np.outer(x1,l@Y); return a,l,G,(al,np.linalg.norm(l@Y),np.sqrt(Pe@N@Pe),np.sqrt(np.linalg.eigvalsh(R.T@N@R)[-1]))
def rng(a,l,G):
    I=np.eye(len(a)); ok=[c for c in FC if max(np.linalg.eigvalsh(np.outer(l,l)-c*c*G-t*(np.outer(a,a)-c*c*I))[0] for t in TS[::2])>0]; return '[%.2f,%.2f]'%(ok[0],ok[-1]) if ok else 'none'
def cases():
    for k2 in (1/3,.5761319757,.6968790018,.7655895725,.8093510178):
        o,h,L,_=css(k2); yield 'k2 %.4f'%k2,o,sl.expm(L*HE),h,h,k2
    for tag,Ts in ((TAGS[0],np.arange(4.0,5.72,.17)),(TAGS[1],(4.0,4.4,4.8,5.3))):
        B,S=bgrun(tag,128,Tend=7.8)
        for T in Ts: K=kit(B,S,T,64); yield tag[4:]+' T %.2f'%K['T'],K['o'],K['P'],K['h'],-state(B,S,K['T']+HE,64)[1],.386
if __name__=='__main__':
    rs=np.random.default_rng(0); co=rs.normal(size=(6,5)); om=omega(YQ)
    print('columns: range of c that is invariant. norm int h_x^2 | same with p=1-<a> | (1-x)^p omega, p=0, 1-<a>, 1 | other axes: x, x^2, x^3, theta, 6 random quintics | blocks al, be, ga, De, (al-De)^2/(4 be ga)')
    for nm,o,P,h0,h1,a in cases():
        N=gramw(o,1+0*YQ); A,l,G,b=blocks(o,N,P,h0,h1,h0,h1); s=[rng(A,l,G)]
        for w in ((1-YQ)**(1-a),om,(1-YQ)**(1-a)*om,(1-YQ)*om): s.append(rng(*blocks(o,gramw(o,w),P,h0,h1,h0,h1)[:3]))
        th=lambda h:h-o.A@h; ax=[(o.x,o.x),(o.x**2,o.x**2),(o.x**3,o.x**3),(th(h0),th(h1))]+[(v,v) for v in [np.polynomial.polynomial.polyval(o.x,np.r_[0,c]) for c in co]]
        z=[rng(*blocks(o,N,P,h0,h1,*q)[:3]) for q in ax]
        print(nm,'|',' '.join(s),'|',' '.join(z),'| %.1f %.1f %.1f %.1f, %.2f'%(*b,(b[0]-b[3])**2/(4*b[1]*b[2])*np.sign(b[0]-b[3])),flush=True)
