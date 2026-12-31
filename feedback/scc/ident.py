"""Symbolic check of every identity used in the proof, modulo the field equations."""
import sympy as S
U,v,e=S.symbols('U v e'); r=S.Function('r')(U,v); p=S.Function('p')(U,v); L=S.Function('L')(U,v)  # Omega^2=exp(L)
O=S.exp(L); ru,rv,pu,pv,Lu,Lv=[S.diff(a,b) for a in (r,p,L) for b in (U,v)]
ruv=(-O/4-ru*rv+O*e**2/(4*r**2))/r; puv=-(rv*pu+ru*pv)/r
ruu=ru*Lu-r*pu**2; rvv=rv*Lv-r*pv**2
Luv=O/(2*r**2)+2*ru*rv/r**2-O*e**2/r**4-2*pu*pv
sub=[(S.diff(r,U,v),ruv),(S.diff(p,U,v),puv),(S.diff(r,U,2),ruu),(S.diff(r,v,2),rvv),(S.diff(L,U,v),Luv)]
z=lambda x:S.simplify(S.expand(x.doit().subs(sub).doit().subs(sub)))
D=S.diff; ka=-O/(4*ru); vp=r/2*(1+4*ru*rv/O+e**2/r**2); mu1=-4*ru*rv/O; Z=pu/ru
# consistency of the system: d_v(ruu)=d_U(ruv)
c1=S.simplify((D(ruu,v)-D(ruv,U)).subs(sub).doit().subs(sub).doit().subs(sub))
chk={'compat':c1,
'lam=kap(1-mu)':z(rv-ka*mu1),
'kap_U':z(D(ka,U)-ka*r*pu**2/ru),
'vpi_v':z(D(vp,v)-r**2*pv**2/(2*ka)),
'vpi_U':z(D(vp,U)-mu1*r**2*pu**2/(2*ru)),
'nu_v':z(ruv-2*ka*ru*(vp-e**2/r)/r**2),
'(r nu)_v':z(D(r*ru,v)-O/4*(e**2/r**2-1)),
'(r lam)_U':z(D(r*rv,U)-O/4*(e**2/r**2-1)),
'raych':z(D(rv/O,v)+r*pv**2/O),
'alpha_U':z(D(r*pv,U)+rv*pu),'beta_v':z(D(r*pu,v)+ru*pv),
'Z_v':z(D(Z,v)+(2*ka*(vp-e**2/r)/r**2+rv/r)*Z+pv/r),
'd_v log Om2 = F + d_v log kap':z(Lv-2*ka*(vp-e**2/r)/r**2-D(ka,v)/ka),
'D_U':z(D(D(ka,U)/ka,v)-ru*(rv*Z**2+2*r*Z*(-(2*ka*(vp-e**2/r)/r**2+rv/r)*Z-pv/r)+r*Z**2*2*ka*(vp-e**2/r)/r**2))}
for k,x in chk.items(): print(k,x)
assert all(x==0 for x in chk.values())
