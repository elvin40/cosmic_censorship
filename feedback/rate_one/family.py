"""Exact family F(eps,c): cones with vertex at the center point r=r0, followed to scales >> r0 (past direction = increasing r), as approximation of N.
Per direction: m (area), n=1-m, A=dlog lam/dlog s, kappa_N=A-1, kappa_area=n/(1-n). Weights r,S:2/3, x,y:1/3, sigma:4/3; s=(r^2+(x^2+y^2)^2)^(3/4) (+ sigma does not enter)."""
import sys,numpy as np,sympy as sp; sys.path.insert(0,'../exact')
from special import metric; from scipy.integrate import solve_ivp
X=sp.symbols('r x y s',real=True); r,x,y,s=X; P=sp.symbols('p0:4'); e,c=sp.symbols('e c')
S=e*(x**2+y**2)+c*(x**2-y**2); g=metric(S,e); D=r**2+S**2
gi=g.inv().applyfunc(sp.simplify); H=sp.simplify((sp.Matrix(P).T*gi*sp.Matrix(P))[0]/2); z=list(X)+list(P)
gr=[sp.diff(H,v) for v in z]; f=gr[4:]+[-q for q in gr[:4]]; J=sp.Matrix(f).jacobian(z)
F=sp.lambdify(z+[e,c],f,'math',cse=True); JF=sp.lambdify(z+[e,c],J.tolist(),'math',cse=True); G=sp.lambdify(list(X)+[e,c],g.tolist(),'math')
def ray(ep,cc,th,ph,L=16.,only=False):
    g0=np.array(G(1.,0,0,0,ep,cc),float); w,V=np.linalg.eigh(g0); i=w.argmin(); T=V[:,i]/np.sqrt(-w[i]); T=T*np.sign(T[0]); E=V[:,[j for j in range(4) if j!=i]]/np.sqrt(np.delete(w,i))
    nv=lambda a,b:np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)]); d=1e-6
    k=T+E@nv(th,ph); a=E@(nv(th+d,ph)-nv(th-d,ph))/2/d; b=E@(nv(th,ph+d)-nv(th,ph-d))/2/d/np.sin(th)
    Y=np.r_[1.,0,0,0,g0@k,np.zeros(4),g0@a,np.zeros(4),g0@b,0.]      # last: affine parameter
    cnt=[0]
    def rhs(q,Y):
        cnt[0]+=1
        if cnt[0]>40000: raise RuntimeError('clock log s not monotone on this ray')
                                                              # q=log s-like clock: dlam/dq = 1/(|k.dlogs|) approx by lam scale
        v=np.array(F(*Y[:8],ep,cc),float); M=np.array(JF(*Y[:8],ep,cc),float); sc=scale(Y)[1](v)
        return np.r_[v,M@Y[8:16],M@Y[16:24],1.]/sc
    def scale(Y):
        r,x,y=Y[:3]; N=r*r+(x*x+y*y)**2; return .75*np.log(N),lambda v:.75*(2*r*v[0]+4*(x*x+y*y)*(x*v[1]+y*v[2]))/N
    if only:                                                            # position only, for the bisection
        def r0(q,Y):
            cnt[0]+=1
            if cnt[0]>40000: raise RuntimeError('clock')
            v=F(*Y,ep,cc); return np.array(v)/scale(Y)[1](v)
        return solve_ivp(r0,[0,L],Y[:8],rtol=1e-10,atol=1e-13,method='DOP853').y[3,-1]
    R=solve_ivp(rhs,[0,L],Y,rtol=1e-10,atol=1e-300 if 0 else 1e-13,method='DOP853',t_eval=np.linspace(0,L,161)); Y=R.y
    if R.status!=0 or R.t[-1]<L: return None
    o=[]
    for j in range(1,Y.shape[1]):
        gg=np.array(G(*Y[:4,j],ep,cc),float); a,b=Y[8:12,j],Y[16:20,j]; o.append(((a@gg@a)*(b@gg@b)-(a@gg@b)**2,Y[24,j],Y[3,j]))
    o=np.array(o); return R.t[1:],.25*np.log(np.abs(o[:,0])),np.log(o[:,1]),o[:,0].min(),abs(H_(Y[:,-1],ep,cc)),Y[3,-1]
Hf=sp.lambdify(z+[e,c],H,'numpy'); H_=lambda Y,ep,cc:float(Hf(*Y[:8],ep,cc))

# Generators of N run from two poles (far past) to an attracting circle (at O). Rays that stay near the circle: bisection in theta on the value of sigma at late q (the two poles give different limits).
def bis(ep,cc,ph,L=14.):
    def sg(th):
        return ray(ep,cc,th,ph,L,True)
    a,b=.02,np.pi-.02; sa,sb=sg(a),sg(b)
    if sa is None or sb is None: return None
    mid=(sa+sb)/2
    for _ in range(46):
        m=(a+b)/2; q=sg(m)
        if q is None: return None
        a,b=(m,b) if (q-mid)*(sa-mid)>0 else (a,m)
    return (a+b)/2
print('eps c | per azimuth: kappa_N and n on the window log s in [9,11] (attracting circle); True = no conjugate point')
for ep,cc in ((0,0),(.3,0),(1,0),(1,.02),(.3,.05),(1,.1),(1,.3),(2,0)):
    o=[]
    for ph in (.2,1.2):
        try: th=bis(ep,cc,ph); R=ray(ep,cc,th,ph,14.) if th else None
        except Exception as ex: R=None; o.append('fail: '+str(ex)[:50])
        if R is None: continue
        t,D2,la,mn,h,_=R; i,j=np.searchsorted(t,[9,11]); A=(la[j]-la[i])/(t[j]-t[i]); m=(D2[j]-D2[i])/(la[j]-la[i]); o.append('%.4f %.4f %s'%(A-1,1-m,mn>0))
    print('%.2f %.2f |'%(ep,cc),' ; '.join(o),flush=True)
