"""Exact identities, by a differential algebra: L and K (calligraphic K of the reports) act as derivations with the background rules; no project code."""
import sympy as S
th,a,ka,sg,t,m,kh,k,lam=S.symbols('theta a kappa sigma tau m kh k lam'); rs,cs,es,dr,dc,de=S.symbols('rs cs es dr dc de'); xs=S.Symbol('xs')   # xs = x sigma_x
T=sg-th+a*th-ka; P2=th**2-ka**2
Lr={th:sg-th,a:(1+a)*(th**2-a),ka:th-a*ka,m:2*th*t-(1+a)*m,kh:t-a*kh-(1+a)*ka*m,k:-(1+a)*m}
Kr={th:a*th-ka,a:(1+a)*(a-ka**2),t:a*t-kh+(1+a)*th*m-T*k,m:(1+a)*m-2*ka*kh-P2*k}
d=lambda f,R:sum(S.diff(f,v)*r for v,r in R.items())
z=lambda n,e:print('%-60s %s'%(n,S.simplify(S.expand(e))==0))
# commutator [L,K]=(1-a)(K+L) on phi gives L kappa; on log(1+a)
z('L kappa from [L,K]phi=(1-a)(K+L)phi',d(ka,Lr)-(Kr[th]+(1-a)*(ka+th)))
Lth=Lr[th]; Kth=Kr[th]
z('[L,K]log(1+a)=(1-a)(K+L)log(1+a)',d(a-ka**2,Lr)-d(th**2-a,{th:Kth,a:Kr[a]})-(1-a)*(th**2-ka**2))
# linearized commutator on m: [L,K]m + (delta) : L(2.2)-K(2.3), delta[L,K]=-(1+a)m... consistency of (2.2),(2.3),(2.4),(2.5)
LK=d(Kr[m],Lr); LKt=S.diff(Kr[m],t)*0
KL=d(Lr[m],{th:Kth,a:Kr[a],t:Kr[t],m:Kr[m]})
# with psi-dependence through tau only via tau in kh; linearize [L,K]f=(1-a)(K+L)f, f=log(1+a): L(dK f+K m)-K L m = (1-a)(dK f+Km+Lm)-(1+a)m(K+L)f, dK=k T
Tf=P2; z('linearized commutator on log(1+a) with (2.1)-(2.5)', S.expand(d(Kr[m]+k*Tf,Lr)-(d(2*th*t-(1+a)*m,{th:Kth,a:Kr[a],t:Kr[t],m:Kr[m]})+k*(d(th**2-a,Lr)+d(th**2-a,{th:Kth,a:Kr[a]})))-(1-a)*(Kr[m]+k*Tf+Lr[m])+(1+a)*m*Tf))
r,c,e=t/m,kh/m,k/m; ro,ch,et=S.symbols('rho chi eta'); sub={t:ro*m,kh:ch*m,k:et*m}; q=lambda f,R:S.simplify(d(f,R).subs(sub))
A=ro-2*th*ro*ch+ch-(1+a)*ka; B=-(1+a)+(1+a)*et-2*th*ro*et; C=-ro-ch+2*ka*ro*ch+(1+a)*th-et*T+P2*ro*et
z('(2.6)',q(c,Lr)-A); z('(2.7)',q(e,Lr)-B); z('(2.8)',q(r,Kr)-C); z('(2.9)',(Kr[m]/m).subs(sub)-((1+a)-2*ka*ch-P2*et))
D=lambda f:S.expand(f.subs({ro:rs+dr,ch:cs+dc,et:es+de},simultaneous=True)-f.subs({ro:rs,ch:cs,et:es},simultaneous=True))
z('deviation chi',D(A)-((1-2*th*rs)*dc+(1-2*th*cs)*dr-2*th*dr*dc)); z('deviation eta',D(B)-((1+a-2*th*rs)*de-2*th*es*dr-2*th*dr*de))
z('deviation rho',D(C)-((-1+2*ka*cs+P2*es)*dr+(2*ka*rs-1)*dc+(P2*rs-T)*de+2*ka*dr*dc+P2*dr*de))
N=2*th*t-a*m; b=-k; DN=d(N,Kr)   # (1.2) of CORE_REFLECTION: z=-kh, zeta=-kappa, K=(x/B)D; Kh-type rule holds for tau,m only with x-derivatives at fixed t: N=d_x(xm)
ze=-ka; R=a*(th**2+ze**2)+2*th*(sg-th+ze); AA=(1+a)*(2*th**2+ze**2)-1-2*a
z('(1.2) of CORE_REFLECTION',DN-((2*a+ze/th)*N+AA*m+(th+a*ze)*(2*(-kh)+m/th)+R*b)); print('   remainder:',S.factor(S.simplify(DN-((2*a+ze/th)*N+AA*m+(th+a*ze)*(2*(-kh)+m/th)+R*b))))
z('2 theta tau = N + a m',S.expand(Lr[m]+m+a*m-2*th*t))
