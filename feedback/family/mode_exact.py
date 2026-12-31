"""Exact growing solution f=(v-x^T A_- x ... )^s of the decoupled equation, v=r-c x^T sigma1 x. Residual of
P f=-4[(w+1)f_v+v f_vv+eps R f_v]-4h f_vv+Lap f, w=2-2i eps, h=c(eps(x^2-y^2)-2xy) with exact rational data."""
import sympy as sp
x,y,v,s,t=sp.symbols('x y v s t'); e,c,k=sp.symbols('e c k',real=True)
z=c*(e-sp.I)/(k-2*sp.I*e)
def test(ev,kv):   # choose eps,k rational, c from (1-k^2)(k^2+4e^2)=4c^2(1+e^2); branch sign: k -> -kv
    cv=sp.sqrt((1-kv**2)*(kv**2+4*ev**2)/(4*(1+ev**2))); o=[]
    for br in (-kv,kv):
        zz=sp.nsimplify(sp.expand_complex(z.subs({e:ev,c:cv,k:br}))); b,dp=sp.re(zz),sp.im(zz); a=(1+br)/2
        # u=a|x|^2+b(x^2-y^2)+2(dp-c)xy ; in v: r-u = v+2c xy... sign of W convention: v=r+c x^T s1 x
        for sg in (1,-1):
            T=v-sg*2*cv*x*y-(a*(x**2+y**2)+b*(x**2-y**2)+2*(dp-cv)*x*y); h=cv*(ev*(x**2-y**2)-2*x*y)
            for rs in (1,-1):
              for ws in (1,-1):
                w=2+ws*2*sp.I*ev; R=lambda f:-y*sp.diff(f,x)+x*sp.diff(f,y)
                ss=-w-(1+br)/2     # exponent
                # P(T^s)/T^(s-2): T_v=1, R(T^(s-1))=(s-1)T^(s-2) R(T)
                P=-4*(w+1)*ss*T-4*v*ss*(ss-1)-rs*4*ev*ss*(ss-1)*R(T)-4*h*ss*(ss-1)+ss*(ss-1)*(sp.diff(T,x)**2+sp.diff(T,y)**2)+ss*T*(sp.diff(T,x,2)+sp.diff(T,y,2))
                if sp.simplify(sp.expand(P))==0: o.append((br,sg,rs,ws,'x-degree n=2 Re s =',sp.re(2*ss)))
    return cv,o
for ev,kv in [(sp.Integer(2),sp.Rational(4,5)),(sp.Integer(1),sp.Rational(1,2)),(sp.Rational(1,3),sp.Rational(9,10))]: print(ev,kv,test(ev,kv))
