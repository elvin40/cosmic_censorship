# Task 1: exact W2, W4 for polynomials from the ingoing-ray formula (AUDIT 5.1) and from the fixed-label expansion (Section 2), V=1
from sympy import *
u,w,t,r,d,y,z,a,b,c=symbols('u w t r d y z a b c')
I=lambda f,v,lo,hi:integrate(expand(f),(v,lo,hi))
def common(h):
    H=lambda s:h.subs(t,s);m=cancel(I(h,t,u,w)/(w-u));q=cancel((I(h**2,t,u,w)-(w-u)*m**2)/(w-u)**2);return H,expand(m),expand(q)
def ray(h):
    H,m,q=common(h);psi=expand(I(I(q*(H(d)-m),w,d,1),u,0,d)).subs(d,1-r)
    H1=expand(H(1-r));H3=diff(expand(psi),r);Z=lambda F:expand(F-cancel(I(F,r,0,r)/r)) if F!=0 else F
    Z=lambda F:expand(F-cancel(integrate(expand(F),r)/r))
    Z1,Z3=Z(H1),Z(H3);A2=integrate(expand(cancel(Z1**2/r)),r);A4=2*integrate(expand(cancel(Z1*Z3/r)),r);mean=lambda F:I(F,r,0,1)
    return factor(mean(A2)),factor(expand(mean(A4)+mean(A2**2)/2-mean(A2)**2))
def label(h):
    H,m,q=common(h);k=lambda Y,Zz:I(q.subs(w,Zz),u,0,Y)          # K_2(y,z)
    my=m.subs({u:y,w:z});kz=k(y,z);h3=expand(I(q.subs(w,z)*(H(z)-m.subs(w,z)),u,0,y));R=1-y;zz=z-y
    prim=lambda F:expand(I(F.subs(z,t),t,y,z))
    ph3=expand(cancel((prim(expand(h3-kz*H(z)))+my*prim(kz))/zz));th=expand(H(z)-my);th3=expand(h3-ph3)
    G1=prim(expand(cancel(th**2/zz)));P=I(th**2,z,y,1)
    K2=I(cancel(P/R**2),y,0,1)
    f=-k(y,y)*P+cancel(2*P/R)*I(kz,z,y,1)+I(expand(2*th*th3+th**2*(G1-kz)),z,y,1)
    K4=I(cancel(expand(f)/R**2),y,0,1);return factor(K2),factor(expand(K4-K2**2/2))
for h in (t,t**2,t**3,a+b*t+c*t**2):
    A,B=ray(h),label(h);assert all(expand(x-y)==0 for x,y in zip(A,B));print(h,'W2 =',A[0],' W4 =',A[1],flush=True)
q=ray(a+b*t+c*t**2);
