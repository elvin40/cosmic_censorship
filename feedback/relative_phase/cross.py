"""Curvature k at which (a) the relative-phase mode of solution 1 crosses rate 0, (b) the complex pair of the rotating self-similar solution crosses rate 0 (target/css.py)."""
from normal import *; from scipy.optimize import brentq
h,x,P,ev=load('1')
for nx,m in ((112,384),(144,512),(176,700)):
    op=Op(nx,0); bg=BG(h,x,P).on(op.o,ev)
    def f(k):
        w,r=spec(flow(op,bg,k,m),P/2); a=[(abs(z+1),q) for z,q in zip(w,r) if abs(z.imag)<1e-9 and z.real<0 and abs(q)>1e-6]; return min(a)[1]
    kc=brentq(f,-.33,-.28,xtol=1e-9); print('echoing: nx',nx,'k_c %.7f kappa %.7f slope %.5f'%(kc,-kc/4,(f(kc+1e-2)-f(kc-1e-2))/2e-2),flush=True)
sys.path.insert(0,D0+'/../target'); import css
for N in (32,44,56):
    x_,D,v=css.start(N); ka=1.; 
    st=.05; vo=v
    while ka>.0755:
        kn=max(ka-st*max(ka,.2),.0755)
        try: vn=css.newton(v+(0 if vo is v else (v-vo)*(kn-ka)/(ka-ko)),x_,D,kn); vo,ko,v,ka=v,ka,vn,kn; st=min(st*1.2,.06)
        except Exception:
            st/=2
            if st<1e-5: raise
    def g(q,out=False):
        global v; v=css.newton(v,x_,D,q); w=css.rates(v,x_,D,q); w=w[(w.imag>1)&(w.imag<6)&(w.real>-.5)&(w.real<1.5)]; z=w[np.argmin(abs(w.real)+0*abs(w.imag))]; z=w[np.argmin(abs(w-(0+3.6j)))]; return z if out else z.real
    try: kc=brentq(g,.07,.0805,xtol=1e-9); z=g(kc,True); print('rotating: N',N,'kappa_c %.7f k_c %.7f pair %s omega %.6f'%(kc,-4*kc,z,v[-1]),flush=True)
    except Exception as e: print(N,e,g(.07,True),g(.08,True))
