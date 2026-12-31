"""Exact fourth-order parts for polynomial data (V=1): Ra4 (radii), Rb4 (field), X4 (metric factor), S; rational arithmetic."""
from sympy import *
y,w,u,t=symbols('y w u t')
pi=lambda p,x,a,b:(lambda P:P.subs(x,b)-P.subs(x,a))(integrate(expand(p),x))
def parts(h):
    """h(v) polynomial in t"""
    H=integrate(h,t);H2=integrate(expand(h*h),t);m=lambda a,b:cancel((H.subs(t,b)-H.subs(t,a))/(b-a))
    q=cancel(((H2.subs(t,w)-H2.subs(t,u))/(w-u)-m(u,w)**2)/(w-u));hw=h.subs(t,w)
    k=expand(pi(q,u,0,y));h3=expand(pi(q*(hw-m(u,w)),u,0,y));m1=m(y,1);D=expand(hw-m1);P0=expand(pi(D**2,w,y,1));R=1-y
    J=lambda f:pi(cancel(f),y,0,1)
    Ra=J((-k.subs(w,y)*P0+2*P0/R*pi(k,w,y,1)-pi(D**2*k,w,y,1))/R**2)
    Rb=J(pi(2*D*h3,w,y,1)/R**2)
    th=expand(cancel(hw-m(y,w)));G=expand(pi(cancel(th.subs(w,t)**2/(t-y)),t,y,w));X=J(pi(th**2*G,w,y,1)/R**2)
    S=J(P0**2/R**2)/2;K2=J(P0/R**2);Mc=J(P0/R**2*(G.subs(w,1)-P0/R));return [nsimplify(z) for z in (K2,Ra,Rb,X,S,Mc)]
if __name__=='__main__':
    r=parts(t);print('h=v',r);assert r[1]+r[2]+r[3]==Rational(13,4320) and r[1]==Rational(1,3456)
    for h in (t**2,1-(1-t)**2,1-(1-t)**3,1-(1-t)**4,1-(1-t)**6,1-(1-t)**8,1-(1-t)**12,t*(1-t),t*(1-t)**2,t*(1-t)**4,t*(1-t)*(1-2*t)):
        K2,Ra,Rb,X,S,Mc=parts(expand(h));print(h,'| Ra4 =',Ra,'Rb4 =',Rb,'eta4 =',Mc+Ra+Rb,'| over K2^2: Ra %.4f Rb %.4f Ra+Rb %.4f eta %.4f entropy %.4f gap %.4f'%tuple(map(float,[Ra/K2**2,Rb/K2**2,(Ra+Rb)/K2**2,(Mc+Ra+Rb)/K2**2,(X-S-Mc)/K2**2,(Ra+Rb+X-S)/K2**2])),flush=True)
