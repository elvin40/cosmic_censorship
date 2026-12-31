# Check of b(nu) b(-2-nu) = 1 + a_H(nu) a_H(-2-nu) for the exterior mode equation
# (1-x^2)F'' + 2 nu x F' + (U(x) - nu(nu+1))F = 0, x = t/r; N: x=-1, H: x=+1.
# phi = r^nu F(t/r) Y_l, potential U real (includes l(l+1)). F smooth at N, F(-1)=1, F ~ a_H + b (1-x)^{1+nu} at H.
from mpmath import mp, mpf, mpc, matrix, lu_solve, taylor, conj, binomial, cos, atan
mp.dps = 60
NT = 400
def frob(V, nu, rho):  # series in y = distance to the cone; returns F, dF/dy at y=1
    c=[mpf(1)]
    for n in range(1,NT):
        m=n+rho
        s=((m-1)*(m-2)-2*nu*(m-1))*c[n-1]-sum(V[j]*c[n-1-j] for j in range(min(n,len(V))))
        c.append(s/(2*m*(m-1-nu)))
    return sum(c), sum((n+rho)*c[n] for n in range(NT))
def scatter(VN,VH,nu):
    k=nu*(nu+1)
    vn=[VN[0]-k]+VN[1:]; vh=[VH[0]-k]+VH[1:]
    F,dF=frob(vn,nu,mpf(0))           # smooth at N, evaluated at x=0
    S,dS=frob(vh,nu,mpf(0)); T,dT=frob(vh,nu,1+nu)
    r=lu_solve(matrix([[S,T],[-dS,-dT]]),matrix([F,dF]))
    return r[0],r[1]
def poly(p):  # U=sum p_i x^i -> Taylor at x=-1 in y=1+x, at x=1 in z=1-x
    d=len(p)
    N=[sum(p[i]*binomial(i,j)*(-1)**(i-j) for i in range(j,d)) for j in range(d)]
    H=[sum(p[i]*binomial(i,j)*(-1)**j for i in range(j,d)) for j in range(d)]
    return N,H
def rep(name,VN,VH):
    for nu in [mpf('0.3'),mpf('0.77'),mpf('-0.4'),mpf('1.6')]:
        a,b=scatter(VN,VH,nu); a2,b2=scatter(VN,VH,-2-nu)
        e=b*b2-1-a*a2; assert abs(e)<1e-20*(1+abs(b*b2)),(name,nu,e)
        print(name,'nu',mp.nstr(nu,4),'a_H',mp.nstr(a,8),'b',mp.nstr(b,8),'b*b_dual',mp.nstr(b*b2,10),'residual',mp.nstr(e,3))
    for t in [mpf('0.2'),mpf(1),mpf(3)]:
        a,b=scatter(VN,VH,mpc(-1,t)); e=abs(b)**2-1-abs(a)**2
        assert abs(e)<1e-20*(1+abs(b)**2); print(name,'nu=-1+%si'%mp.nstr(t,3),'|b|^2',mp.nstr(abs(b)**2,10),'1+|a|^2',mp.nstr(1+abs(a)**2,10))
rep('flat l=0',*poly([mpf(0)])); rep('flat l=2',*poly([mpf(6)]))
rep('U=2+3x-x^2+x^3',*poly([mpf(2),mpf(3),mpf(-1),mpf(1)]))
U=lambda x:(lambda c:2*(2*c*c-1))((x*x-1)/(x*x+1))   # wave map R^{1+3}->S^3 around 2 arctan(r/(-t))
VN=taylor(lambda y:U(y-1),0,NT) ; VH=taylor(lambda z:U(1-z),0,NT)
rep('wave map',VN,VH)
a,b=scatter(VN,VH,mpf('0.54246635')); print('wave map slowest mode: a_H',mp.nstr(a,8),'b',mp.nstr(b,8),' b*2^{1+nu}',mp.nstr(b*2**mpf('1.54246635'),8))
