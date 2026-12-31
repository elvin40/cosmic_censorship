"""Checks for NOSYM_INSTABILITY.md. 1: identities. 2: count of singular factors. 3: shell criterion in spherical symmetry."""
import re, numpy as np, sympy as sp
# 1. Minkowski cone r=1-u: coefficient of trchi*trchib in the transport equation, and the threshold J*theta_L
u=sp.symbols('u',positive=True); r=1-u; tc,tb,K=2/r,-2/r,1/r**2
print('1a residual, coefficient 1  :',sp.simplify(sp.diff(tc,u)+tc*tb+2*K))
print('1a residual, coefficient 1/2:',sp.simplify(sp.diff(tc,u)+tc*tb/2+2*K))
# self-similar cone: affine lambda, sqrtJ=r, r''=-r phi'^2, a=(r phi'/r')^2=k2 constant, blueshift |r'|=r^{-k2}
x,k2=sp.symbols('x k2',positive=True)  # x=r as parameter, r'=-x^{-k2}
rp=-x**(-k2); rpp=sp.diff(rp,x)*rp; a=-rpp*x/rp**2
print('1b a on the self-similar cone:',sp.simplify(a))
# 2. every space-time error term of the energy estimates (list in liliu_higher/terms.py)
src=open('../liliu_higher/terms.py').read()
P={'chih','chih+','omega','Lphi','DLphi+','beta'}; TOP=('+','+u','+v'); bad=0; hist={}
for blk,ln in re.findall(r"# (tau_\d)[^\n]*\n(.*?)add\('tau",src,re.S):
    for name,fac in re.findall(r"\('([^']+)',-?\d+,-?\d+,\[([^\]]*)\]\)",ln):
        f=re.findall(r"'([^']+)'",fac); p=[z for z in f if z in P]; hist.setdefault(blk,{}).setdefault(len(p),0); hist[blk][len(p)]+=1
        lim=2 if blk in('tau_1','tau_3') else 1
        if len(p)>lim: bad+=1; print('   exceeds',blk,name,f)
print('2 number of terms by count of singular factors:',hist,'exceeding:',bad)
# 3. spherical Einstein-scalar strip, g=-4 Om^2 du dv/... with g(d_u,d_v)=-2Om^2, Ric=2dphi dphi
def run(delta,e,us=0.6,k=0.6,nu=1500,nv=240,rv0=0.8,back=0.5):
    q=lambda y: np.where((y>0)&(y<1),np.sin(2*np.pi*y)*np.sqrt(2),0)*1.
    hu,hv=us/nu,delta/nv; v=np.linspace(0,delta,nv+1)
    # N: Om=1, r_uu=-r phi_u^2, phi_u=k|r_u|/r
    R=np.empty(nu+1);RU=np.empty(nu+1);PU=np.empty(nu+1);R[0],RU[0]=1,-1
    g=lambda y:np.array([y[1],-k*k*y[1]**2/y[0]])
    y=np.array([1.,-1.])
    for i in range(nu):
        a1=g(y);a2=g(y+hu*a1/2);a3=g(y+hu*a2/2);a4=g(y+hu*a3); y=y+hu*(a1+2*a2+2*a3+a4)/6; R[i+1],RU[i+1]=y
    PU=k*np.abs(RU)/R
    # C0: Om=1, r_vv=-r phi_v^2
    pv=back+e/np.sqrt(delta)*q(v/delta)
    rr=np.empty(nv+1);rv=np.empty(nv+1);rr[0],rv[0]=1,rv0
    for j in range(nv):
        m=.5*(pv[j]+pv[j+1]); rm=rr[j]+hv/2*rv[j]; rvm=rv[j]-hv/2*rr[j]*pv[j]**2
        rr[j+1]=rr[j]+hv*rvm; rv[j+1]=rv[j]-hv*rm*m*m
    lo=np.zeros(nv+1); h0=None
    # march in u; unknown X=r r_v, Y=r phi_v, Z=d_v log Om^2 ; r_u, phi_u by v-integration
    X=rr*rv; Y=rr*pv; Z=np.zeros(nv+1); r=rr.copy()
    cum=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)*hv])
    def rhs(r,X,Y,Z,i):
        Rb,RUb,PUb=i; om=np.exp(cum(Z)); W=Rb*RUb-cum(om)      # r r_u
        ru=W/r; f=X/r**2                                       # d_v(r phi_u)=-(r_u)phi_v
        phv=Y/r; rpu=Rb*PUb-0*r; 
        # d_v(phi_u) = -(r_u phi_v + r_v phi_u)/r -> d_v(r phi_u) = -r_u phi_v
        rpu=Rb*PUb-cum(ru*phv); pu=rpu/r
        rv=X/r
        return ru, -om, -rv*pu, 2*(om+ru*rv)/r**2-2*pu*phv
    for i in range(nu):
        N0=(R[i],RU[i],PU[i]);N1=(R[i+1],RU[i+1],PU[i+1])
        S=(r,X,Y,Z); d0=rhs(*S,N0); S1=[s+hu*d for s,d in zip(S,d0)]; d1=rhs(*S1,N1)
        r,X,Y,Z=[s+hu*(p+w)/2 for s,p,w in zip(S,d0,d1)]
    return 2*X[0],2*X[-1]
for e in (0.3,0.6,0.8):
    for d in (4e-2,1e-2,2.5e-3,6.25e-4):
        h,out=run(d,e); print(f'3 e={e} delta={d:.2e} h={h:.4f} predicted h-2e^2={h-2*e*e:+.4f} computed={out:+.4f} error={out-h+2*e*e:+.4f}')
# 4. exponent of the bad volume for the K-parameter family, eps=hbar^{1/4}
for K in (4,5,6): print('4 K',K,'bad volume ~ eps^',K-4)
