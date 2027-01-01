"""Chain exit cone -> rest -> entry cone -> passage -> exit cone for entry weights built from the accepted functional b=P^T(h_x w_x).
Exit cone as in QUADRATIC_PASSAGE: axis h_x, weight w_x, gamma_x=0.4. Entry cone {<u,p>^2>=g<p,p>} in the weight w_e, modulo V_x.
delivered = largest g that the rest delivers from the exit cone; threshold = smallest g for which the passage maps the entry cone into the exit cone (both with the full matrices).
weights: pA = X^2 (1+X^2)^((-A-2)/2); rX = sm(b)/sm(u_X-cV_x)+FL*p4, c = orthogonal projection in the weight p4 (continuous in time) (sm = local mean square in asinh X, width SG), X in v,R,h: u=arriving direction (reference), plateau formula times theta, h_x. Factor (1-x) in p and in the floor.
axes: h, R, v, and b = b/w. usage: join.py tau_e m "weights" "axes" names"""
from base import *; from limitgap import zeros,jve_log; from scipy.optimize import brentq
import quad
SG=float(os.environ.get('SG',.3)); FL=float(os.environ.get('FL',1e-2)); GX=float(os.environ.get('GX',.4)); TX=float(os.environ.get('TX',.75))
un=lambda v:v/np.linalg.norm(v)
def plateau(b,f,eta=1.):
    """R of Theorem 2 as p, x^-2 y, log x -> log x-eta, times X^2/(1+X^2)"""
    x=b.x; X=x/f['rc']; Z=2.08*b.H; mu=zeros(Z)[0]; Lc=-np.log(f['rc']); xx=np.maximum(x,1e-12); q=np.clip((eta-np.log(xx))/(Lc+eta),1e-12,1.); z=Z*np.sqrt(q); y=-(mu+1)*np.log(z)+jve_log(mu+1,np.minimum(z,Z*.999999)); return np.exp(y-y.max())/xx**2*f['rc']**2*X**2/(1+X**2)
def sm(b,f,g,sg):
    """square root of the local mean of g^2 in s=asinh X"""
    s=np.arcsinh(b.x/f['rc']); ds=b.Q/np.sqrt(f['rc']**2+b.x**2); K=np.exp(-.5*((s[:,None]-s[None])/sg)**2)*ds[None]; K/=K.sum(1)[:,None]; return np.sqrt(K@(g*g))
class Fw(Fr):
    def __init__(s,b,f,w): s.f=f; s.w=w; s.r=np.sqrt(b.Q*w); s.e=un(s.r*f['Vx']); u=s.pr(s.r*f['hx']); s.nh=np.linalg.norm(u); s.u=u/s.nh
def dens(b,f,B,m=60):
    """density of the functional B: L2(ds)-projection on m splines in asinh X (the nodal values B/Q are noisy at element ends)"""
    T=splines(b,m,f['rc']); ds=b.Q/np.sqrt(f['rc']**2+b.x**2); return T@np.linalg.solve(T.T@(ds[:,None]*T),T.T@B)/np.sqrt(f['rc']**2+b.x**2)
def weight_e(b,f,kind,B,us):
    X=b.x/f['rc']; c=np.maximum(1-b.x,0); pw=lambda A:X**2*(1+X*X)**((-A-2)/2)*c
    if kind[0]=='p': return pw(float(kind[1:]))
    d=dens(b,f,B); z=us[kind[1]]; q=b.Q*pw(4.); z=z-(q@(z*f['Vx']))/(q@f['Vx']**2)*f['Vx']; cs=X**2/(1+X**2)*c; g=sm(b,f,d/np.maximum(X**2/(1+X**2)*np.maximum(c,.03),1e-300)*(b.x>0),SG)/np.maximum(sm(b,f,z,SG),1e-300); g=cs*np.where(X<.1,np.interp(.1,X,g),np.where(b.x>.97,np.interp(.97,b.x,g),g)); i1=np.argmin(abs(X-1)); return g/g[i1]+FL*pw(4.)/pw(4.)[i1]
def maps(nm,te):
    """P, L (at exact times), fields; cached"""
    R=Run(nm,48); b=R.b; tf=R.tf; out=[]
    for t,(t0,t1) in (('P',(tf+te,tf+TX)),('L',(tf+TX-b.H,tf+te))):
        fn=CA+'/J_%s_%s_%g_%g.npy'%(t,nm,te,TX)
        if not os.path.exists(fn): np.save(fn+'.tmp.npy',expo(b,t0,t1)); os.replace(fn+'.tmp.npy',fn)
        out.append(np.load(fn))
    return R,b,*out,b.f((tf+te)/b.H),b.f((tf+TX)/b.H)
def setup(nm,te,m):
    R,b,P,L,fe,fx=maps(nm,te); Fx=Fr(R,0,(2.,-2.,1.),f=fx); B=P.T@(Fx.r*Fx.u); v=L@fx['hx']; us=dict(h=fe['hx'],R=plateau(b,fe)*fe['th'],v=v/abs(v).max()); qx,Tx=data(R,Fx,m); return R,b,P,L,fe,fx,Fx,B,us,qx,Tx
def chain(T,w,axes,m,gx=None):
    R,b,P,L,fe,fx,Fx,B,us,qx,Tx=T; gx=gx or GX; Fe=Fw(b,fe,w); qe,Te=data(R,Fe,m); Pm=Fx.pr(Fx.r[:,None]*(P@Te)); Lm=Fe.pr(Fe.r[:,None]*(L@Tx)); sP,UP=np.linalg.eigh(Pm.T@Pm); sL,UL=np.linalg.eigh(Lm.T@Lm); sP,sL=np.maximum(sP,1e-300),np.maximum(sL,1e-300); aP=UP.T@(Pm.T@Fx.u); cx=UL.T@(qx.T@Fx.u); be=un(Pm.T@Fx.u); ve=un(qe.T@un(Lm@(qx.T@Fx.u))); o={}; o['cos2(v,b)']=(be@ve)**2
    for a in axes:
        ue=qe@be if a=='b' else un(Fe.pr(Fe.r*us[a])); c=qe.T@ue; pas=lambda g:nxt(sP,aP,UP.T@c,g)[0]-np.log(gx); y=nxt(sL,UL.T@(Lm.T@ue),cx,gx)[0]; dl=np.exp(y) if y>-12 else 0.
        if pas(.985)<0: th=1.
        else:
            lo,hi=1e-3,.985
            if pas(lo)>0: hi=lo
            else:
                for _ in range(14):
                    g=(lo*hi)**.5 if hi<.1 else (lo+hi)/2
                    if pas(g)>0: hi=g
                    else: lo=g
            th=hi
        out=np.exp(pas(dl))*gx if dl>th else 0.; o[a]=(th,dl,out,1-(c@be)**2,(c@ve)**2)
    return o
if __name__=='__main__':
    te,m=float(sys.argv[1]),int(sys.argv[2]); W=sys.argv[3].split(','); A=sys.argv[4].split(',')
    for nm in sys.argv[5:]:
        T=setup(nm,te,m); b,fe=T[1],T[4]
        for k in W:
            w=weight_e(b,fe,k,T[7],T[8]); o=chain(T,w,A,m); print('%s H %.2f tau_e %.2f w %-4s cos2(v,b) %.3f | '%(nm,b.H,te,k,o['cos2(v,b)'])+' | '.join('%s: threshold %.3f delivered %.3f out %.3f (rank one %.3f %.3f)'%((a,)+o[a]) for a in A),flush=True)
