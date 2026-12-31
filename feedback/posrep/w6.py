"""Closed form of W6 by the restart identity, checked exactly.
Linear restart flow: h_a(x)=h(1-(1-x)a), a from 1 to 0 (cone u=1-a). X3=-(int_x^1 k2)h_x+k2 th, k2(x)=x^-2 P(x), P=int_0^x th^2; X5 the same with k4(x)=x^-2[int_0^x A th^2 - P int_0^1 A], A=int_0^x th^2/x.
 (*) W4=int_0^1 [k4-k2 W2+DW2[X3]] da/a,  W6=int_0^1 [k6-k4W2-k2W4+DW2[X5]+DW4[X3]] da/a, all at x=1 for the data h_a."""
from exactser import *
import flint
from flint import fmpq_poly as FP
x=FP([0,1]);one=FP([1])
def I0(p): return p.integral()
def dv(p,q): 
    a,b=divmod(p,q);assert b==0;return a
def lift(p): return sum((c*(Y+X)**i for i,c in enumerate(p.coeffs())),Z)
def W(p,n): return ev(coeffs(lift(p),n),1,1)[n-1] if p.degree()>0 else fmpq(0)
def lincoef(F,deg):     # coefficient of eps in polynomial F(eps) of degree <=deg
    pts=list(range(deg+1));V=fmpq_mat(deg+1,deg+1,[fmpq(t)**j for t in pts for j in range(deg+1)]);s=V.solve(fmpq_mat(deg+1,1,[F(t) for t in pts]));return s[1,0]
def rates(h):
    th=h-dv(I0(h),x);P=I0(th*th);A=I0(dv(th*th,x));mA=A.integral()(1);k2=dv(P,x*x);q4=I0(A*th*th);k4=dv(q4-P*mA,x*x);m2=(A*A).integral()(1)/2
    q6=I0(A*A*th*th)/2;k6=dv(q6-q4*mA+P*(mA*mA-m2),x*x)      # 1/int e^A = 1-mA+(mA^2-m2)
    tail=lambda k:I0(k)(1)-I0(k);X3=-tail(k2)*h.derivative()+k2*th;X5=-tail(k4)*h.derivative()+k4*th
    W2,W4=W(h,1),W(h,2);D23=lincoef(lambda e:W(h+e*X3,1),2);D25=lincoef(lambda e:W(h+e*X5,1),2);D43=lincoef(lambda e:W(h+e*X3,2),4)
    return k4(1)-k2(1)*W2+D23, k6(1)-k4(1)*W2-k2(1)*W4+D25+D43,k2(1),W2,W4
def cut(h,a): return h(1-(1-x)*a)
def intda(F,deg):       # int_0^1 F(a)/a da for polynomial F of degree<=deg with F(0)=0
    n=deg;pts=[fmpq(j+1,n) for j in range(n)];V=fmpq_mat(n,n,[t**j for t in pts for j in range(n)]);s=V.solve(fmpq_mat(n,1,[F(t)/t for t in pts]));return sum((s[j,0]/(j+1) for j in range(n)),fmpq(0))
if __name__=='__main__':
    for h in (x,x*x,x-3*x*x):
        d=h.degree();r4=intda(lambda a:rates(cut(h,a))[0],4*d);r6=intda(lambda a:rates(cut(h,a))[1],6*d);print(h,'W4',r4==W(h,2),'W6',r6==W(h,3),r6,flush=True)
