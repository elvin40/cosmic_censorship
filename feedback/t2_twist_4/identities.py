"""Symbolic checks for T2_TWIST_4.md. Uses t2_twist_2/curvature.py (normalized Weyl matrix Q=E+iB)."""
import sys, io, contextlib, sympy as sp
sys.path.insert(0,'../t2_twist_2')
with contextlib.redirect_stdout(io.StringIO()): import curvature as C
zP,zQ,JP,JQ,s=C.zP,C.zQ,C.JP,C.JQ,C.sw; w=s**2; I=sp.I; YzP,YzQ,YJP,YJQ=C.dz; Q=C.E+I*C.B
ok=lambda n,e: print(n, sp.simplify(sp.expand(e))==0)
rr=sp.symbols('a:h',real=True); real=dict(zip((zP,zQ,JP,JQ,YzP,YzQ,YJP,YJQ),rr)); R=lambda e:sp.expand(sp.sympify(e).subs(real))
Zp=(zP+JP)+I*(zQ+JQ); Zm=(zP-JP)+I*(zQ-JQ); Pp=(YzP+YJP)+I*(YzQ+YJQ); Pm=(YzP-YJP)+I*(YzQ-YJQ); Pmb=(YzP-YJP)-I*(YzQ-YJQ)
x=zP-1; e=zP**2+zQ**2+JP**2+JQ**2; zJ=zP*JP+zQ*JQ
dt={zP:-YJP+w/2*zP-zQ**2+JQ**2,JP:(-1+w/2)*JP-YzP,zQ:-YJQ+w/2*zQ+x*zQ-JP*JQ,JQ:(-1+w/2)*JQ-YzQ-x*JQ+JP*zQ,s:s*(1-e/4+w/4)}
Y={zP:YzP,zQ:YzQ,JP:YJP,JQ:YJQ,s:s*zJ/2}
D=lambda f,sg:sum(sp.diff(f,v)*(dt[v]+sg*Y[v]) for v in dt)
ok('(1) D+Z+ = (w-1)/2 Z+ + Z-/2 + i Im Z-(Z+ -1):',D(Zp,1)-((w-1)/2*Zp+Zm/2+I*(zQ-JQ)*(Zp-1)))
ok('(1) D-Z- = (w-1)/2 Z- + Z+/2 + i Im Z+(Z- -1):',D(Zm,-1)-((w-1)/2*Zm+Zp/2+I*(zQ+JQ)*(Zm-1)))
# (2) W+ = P+ - Z-/4 - (i/2) Im Z- (Z+ -1)
for sg,Za,Zb,Pa,Pb,ib,iPb in((1,Zp,Zm,Pp,Pm,zQ-JQ,YzQ-YJQ),(-1,Zm,Zp,Pm,Pp,zQ+JQ,YzQ+YJQ)):
    # D_s P_a = Y(D_s Z_a) + (w/2-1)P_a
    rhs=(w-1)/2*Za+Zb/2+I*ib*(Za-1); YF=sum(sp.diff(rhs,v)*Y[v] for v in Y)
    DW=YF+(w/2-1)*Pa-sg*D(Zb/4+I/2*ib*(Za-1),sg)
    W=Pa-sg*(Zb/4+I/2*ib*(Za-1)); rest=sp.expand(DW-(w-sp.Rational(3,2)+I*ib)*W)
    print('(2) D W - (w-3/2+i Im Z)W contains no Y-derivative:',sg,all(sp.expand(sp.diff(rest,d))==0 for d in C.dz))
# (3) tr Q^2 = -1/2 (P+ + c+)(conj P- + c-) + algebraic
T=sp.expand((Q*Q).trace()); ap=(Q[1,1]-Q[2,2])/2+I*Q[1,2]; am=(Q[1,1]-Q[2,2])/2-I*Q[1,2]
print('(3) -2(a+ib)-P+ and 2(a-ib)-conj P- algebraic:',all(sp.expand(sp.diff(sp.expand(-2*ap-Pp),d))==0 and sp.expand(sp.diff(sp.expand(2*am-Pmb),d))==0 for d in C.dz))
ok('(3) tr Q^2 = 2(a+ib)(a-ib)+3/2 Qtt^2+2(Qtx^2+Qty^2):',T-2*ap*am-sp.Rational(3,2)*Q[0,0]**2-2*(Q[0,1]**2+Q[0,2]**2))
ok('(3) F = 8 Re tr Q^2:',R(C.F)-8*sp.re(R(T)))
# (4) transport weight
kap=(x**2+zQ**2+JP**2+JQ**2+w+3)/4
for sg in(1,-1):
    DN=w/2-kap+sg*(zJ-JP)/2
    ok(f'(4) w-3/2-2 D ln N = (|x-+J|^2+w)/2, sign {sg}:',w-sp.Rational(3,2)-2*DN-((x-sg*JP)**2+(zQ-sg*JQ)**2+w)/2)
    ok(f'(4) D ln w = 2+w/2-|z-+J|^2/2, sign {sg}:',2*D(s,sg)/s-(2+w/2-((zP-sg*JP)**2+(zQ-sg*JQ)**2)/2))
# (5) constant state
c={zP:0,zQ:0,JQ:0,JP:sp.sqrt(6),s:sp.sqrt(2)}; c0={**{d:0 for d in C.dz},**c}; q=Q.subs(c0).applyfunc(sp.simplify)
print('(5) constant state: time derivatives',[sp.simplify(dt[v].subs(c0)) for v in dt],'z.J',zJ.subs(c0),'Q',q.tolist(),'trQ2',sp.simplify((q*q).trace()),'trQ3',sp.simplify((q**3).trace()),'Q^2=0?',(q*q).applyfunc(sp.simplify)==sp.zeros(3),'Q^3=0?',(q**3).applyfunc(sp.simplify)==sp.zeros(3))
# (6) expanding energy at the constant state
j=sp.sqrt(6); X=sp.symbols('X'); p,u,S,qq,om=[sp.Function(n)(X) for n in('p','u','S','q','om')]; d=lambda f:sp.diff(f,X)
op=d(om)/j  # constraint p=om'/j
t={p:-d(u)+p,u:j*om-d(p),om:om-j*u,S:-d(qq)-j*qq,qq:-d(S)+qq+j*S}
V=p**2+u**2+om**2-u*om/j+S**2+qq**2+S*qq/j
Vt=sum(sp.diff(V,f)*t[f] for f in t); flux=2*p*u-p*om/j+2*S*qq+(S**2+qq**2)/(2*j)
ok('(6) V_t + flux_X = V with om_X = j p:',sp.expand(Vt+d(flux)-V).subs(d(om),j*p))
# linearization itself
ep=sp.symbols('ep'); 
lin={zP:p,JP:u,zQ:S,JQ:qq}; sub={zP:ep*p,JP:j+ep*u,zQ:ep*S,JQ:ep*qq,s:sp.sqrt(2)*sp.exp(ep*om/2),YzP:ep*d(p),YJP:ep*d(u),YzQ:ep*d(S),YJQ:ep*d(qq)}
for v,f in lin.items(): ok('(6) linearization '+str(v),sp.diff(dt[v].subs(sub),ep).subs(ep,0).doit()-t[f])
ok('(6) linearization ln w',sp.diff((2*dt[s]/s).subs(sub),ep).subs(ep,0).doit()-t[om]); ok('(6) constraint',sp.diff(zJ.subs(sub),ep).subs(ep,0).doit()-j*p)
# (7) the metric
r,X1,y,U=sp.symbols('r x y u',positive=True); co=[r,X1,y,U]
g=sp.Matrix([[0,0,0,-1],[0,r**2/X1**3,0,0],[0,0,r**2/X1**3,0],[-1,0,0,sp.Rational(3,2)*X1]]); gi=g.inv()
G=[[[sum(gi[a,m]*(sp.diff(g[m,b],co[c])+sp.diff(g[m,c],co[b])-sp.diff(g[b,c],co[m])) for m in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Ric=sp.Matrix(4,4,lambda b,c:sp.simplify(sum(sp.diff(G[a][b][c],co[a])-sp.diff(G[a][b][a],co[c])+sum(G[a][a][m]*G[m][b][c]-G[a][c][m]*G[m][b][a] for m in range(4)) for a in range(4))))
Rr=sp.sqrt(g[2,2]*g[3,3]); gr=lambda f,h:sp.simplify(sum(gi[a,b]*sp.diff(f,co[a])*sp.diff(h,co[b]) for a in range(4) for b in range(4))); L=sp.log(g[2,2]); lr=sp.log(Rr)
print('(7) metric r^2/x^3(dx^2+dy^2)-2du dr+(3/2)x du^2: Ricci=0',Ric==sp.zeros(4),' R^2=',sp.simplify(Rr**2),' |dR|^2=',gr(Rr,Rr),' z_P=',sp.simplify(gr(L,lr)/gr(lr,lr)),' J_P^2=',sp.simplify(gr(L,lr)**2/gr(lr,lr)**2-gr(L,L)/gr(lr,lr)))
