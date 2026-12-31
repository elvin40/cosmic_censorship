"""Scalar averages of the backgrounds, against the non-spherical rates. Writes predict.json"""
import sys,json; sys.argv=['x']; from other import *
def avg(o,half):
    """averages over one period of t=-log r_C ; tau=central proper time to the singular point, r_C=e^-t"""
    n=600; T=np.arange(n)/n; R=[]
    for t in T:
        q=o.at(t); W=float(np.real(np.exp(2j*np.pi*o.k*t)@o.f['W'])); w=q['w']; x=q['x']; G=q['G']; B=q['B']
        # phi_t at the center at fixed x from the wave equation: h_t=(B-x)h_x+..., at x=0 h_t=B0*h_x, h_x(0)=2 phi_x(0)
        c=o.Vi@np.array([w,G,B]).T; e0=Ch.chebvander(np.array([1.]),o.M-1)[0]; w0,G0,B0=e0@c; mu=1-B/G; y=np.linspace(0,1,801); vy=Ch.chebvander(2*y-1,o.M-1); X=vy@(o.Vi@x); muy=vy@(o.Vi@mu); sel=np.argsort(X); trap=lambda f:np.trapezoid(f[sel],X[sel])
        wy=vy@(o.Vi@w); R.append((W,N:=B0,2*B0*w0,1/(1-mu[0])-1,mu.max(),trap(muy),trap(X*wy**2),mu[0]))
    W,N,pt,a,mm,mi,th2,mC=np.array(R).T; W=W/W.mean(); H=o.H; t=np.r_[0,np.cumsum((W+np.r_[W[1:],W[:1]])/2)]/n*H; tt=t[:-1]
    # tau(t)=int_t^inf 2N e^-t dt : periodic extension
    f=2*N*np.exp(-tt)*W*H/n; F=np.cumsum(f[::-1])[::-1]-f/2; tau=F+f.sum()/(1-np.exp(-H))*np.exp(-H); lt=2*N*np.exp(-tt)/tau       # -d ln tau/dt
    m=lambda q:float((q*W).mean()); return dict(kappa=m(a),rho=m((pt/lt)**2*lt),phit2=m(pt**2),mumax=m(mm),muint=m(mi),lnG=m(th2),muC=m(mC),focus=m(pt**2/3))
SOL=[('css',k,'css %.3f'%k) for k in (1/3,0.5761319757,.69688,.76559,.80935)]+[('dss',n,'solution %d'%(n-100)) for n in (101,102,103)]+[('dr',f,p) for f,p in (('rising/st/e28d.npz:97:8:12','P=3.940'),('stable_naked/sol/d3b.npz:89:8:11','P=4.580'),('stable_naked/sol/d4b.npz:113:9:11','P=5.15'),('stable_naked/sol/d2c.npz:145:8:11','P=9.227'))]
out={}
for ty,a,nm in SOL:
    o=Bg(css(a,56),56) if ty=='css' else Op(a,{101:200,102:200,103:220}[a]) if ty=='dss' else (lambda p:Bg(drift(p[0],*map(int,p[1:]),120),120))(a.split(':')); r=avg(o,0); out[nm]=r; print('%-11s'%nm,' '.join('%s %.4f'%z for z in r.items()),flush=True)
json.dump(out,open(SH+'/predict.json','w'),indent=1)
