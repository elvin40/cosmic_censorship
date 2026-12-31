"""Expansion of the leading rate for long periods from the formal condition J_nu(Z)=0, rate=1+nu log(2+sqrt3)/H (MODECOUNT), Z=cH+delta. Fit of (c,delta) to the computed leading rates; three-term expansion with the first Airy zero."""
import numpy as np; from scipy.special import jv,ai_zeros; from scipy.optimize import brentq,least_squares
L=np.log(2+np.sqrt(3)); H=np.array([3.8482,5.6625,7.5057,9.3422,11.15,13.003]); lam=np.array([2.877,3.093,3.213,3.289,3.34,3.37]); Zb=np.array([7.74,11.67,15.57]); a1=-ai_zeros(1)[0][0]
def nu1(Z): z0=Z-a1*(Z/2)**(1/3); return brentq(lambda v:jv(v,Z),z0-.6,z0+1.2)
f=lambda c,d,h:1+L/h*nu1(c*h+d); air=lambda c,d,h:1+L*(c-a1*(c/2)**(1/3)*h**(-2/3)+d/h)
print('no fit, Z from the background (solutions 2,3,4):',[round(1+L/h*nu1(z),3) for h,z in zip(H,Zb)])
for idx in ([0,1,2,3],[1,2,3],[2,3]):
    r=least_squares(lambda p:[f(*p,H[i])-lam[i] for i in idx],[2.,1.]); c,d=r.x; print('fit on solutions',[i+2 for i in idx],'c %.3f delta %.3f'%(c,d),'rates 2..7',[round(f(c,d,h),3) for h in H],'three-term',[round(air(c,d,h),3) for h in H],'limit 1+c log(2+sqrt3) = %.3f'%(1+c*L))
print('computed',lam)
