import sympy as sp
h,hy,m,z,I,b,nt,Z,Zv,n=sp.symbols('h h_y m z I b nt Z Z_v nu')
# flat: theta=h-p, p=phi(y,w), Z=p-h_y, Zv=z-h_y, event factor b=(p-m)
p=sp.Symbol('p');th=h-p;q=th**2+(p-hy)*(2*(z-hy)-(p-hy))+2*(p-m)*(th+(p-hy)-(z-hy))
print(sp.expand(q-((h-m)**2+(hy-z)**2-(m-z)**2)),sp.expand(q-((h-hy)**2+2*(hy-m)*(h-z))))
# square form: b=I Z/nu - c
c=sp.Symbol('c');e=I*(nt**2/n+Z*(2*Zv-Z)/n)+2*(I*Z/n-c)*(nt+Z-Zv)     # nt=nu*theta
print(sp.expand(e-(I*(nt+Z)**2/n+2*c*(Zv-Z-nt))))
# omega equation: a_v, a_y, nu_v, lam_y from the field equations; omega=phi_y+K_y beta-beta_y, beta=r phi_y/nu
r,a,l,nu,t,be,om=sp.symbols('r a lambda nu theta beta omega')
Ky=a*nu/r;av=(1+a)*l/r*(t**2-a);ay=(1+a)*nu/r*(a-be**2);phv=t*l/r;phy=nu*be/r
bv=phv-be*l*a/r;by=phy+Ky*be-om
mix_nu=ay*l/r+a*(-l*Ky)/r+a*l*nu/r**2          # (log nu)_yv=(lambda a/r)_y
Kyv=av*nu/r+a*(l*nu*a/r)/r-a*nu*l/r**2
phyv=(nu*phv-l*phy)/r
byv=phyv-by*l*a/r-be*mix_nu
omv=phyv+Kyv*be+Ky*bv-byv
print(sp.simplify(omv+l*a/r*om-l*nu/r**2*(t+be)*((1+a)*be*(t-be)+a)))
