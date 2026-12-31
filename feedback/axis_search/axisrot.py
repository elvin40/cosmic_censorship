"""Rotation part of nabla K on the axis of g_eps: F_xy = K_phi/g_phiphi at rho->0. It is odd in z, so its values at the two poles are opposite."""
import sympy as sp
h,r,z,e=sp.symbols('eta rho z epsilon',positive=True)
G=h**4+e**2*r**4;H=h**2+e**2*r**2;A=e*r**2*h**2*(r**2-h**2)/H
Kphi=H/G*A*sp.Rational(4,3)*z; gpp=H/G*A**2+r**2*h**2*G/H
Om=sp.limit(sp.simplify(Kphi/gpp),r,0); print('F_xy on the axis =',Om,'; at the poles z=+-eta^4/4:',Om.subs(z,h**4/4),Om.subs(z,-h**4/4))
# boost part on the axis: metric -eta^4 d eta^2 + eta^-2 dz^2, K=(eta/3) d_eta+(4/3) z d_z ; F_eta z=(1/2)(d_eta K_z-d_z K_eta), eps_eta z=eta
Kz=sp.Rational(4,3)*z/h**2; f=sp.diff(Kz,h)/2/h; print('boost part f =',sp.simplify(f),' at poles',sp.simplify(f.subs(z,h**4/4)),sp.simplify(f.subs(z,-h**4/4)))
