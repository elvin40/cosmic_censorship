# Weak field, eternal data h(w)=f(x), x=-log(s), s=V0-w, V at s=1. dK2/dx = Q(f).
# form A (local): int_0^inf r^-2 [3 hbar^2 - 2 avg h^2] dr with h relative to h(V), averages over the last length r
# form B (kernel): (1/2) int int h'(a)h'(b)|a-b|/max(a,b)^2, a,b = distance from V
from mpmath import *
mp.dps=30
P=[mpf(0),1,4,20,200,10**4,10**7,10**12]
def one(l,m): # int_0^inf db b^-2 m(1+b)^(-1-m) [b-((1+b)^(1-l)-1)/(1-l)]
    def F(x):
        b=exp(x); g=b-((1+b)**(1-l)-1)/(1-l) if b>1e-6 else l*b*b/2
        return m*(1+b)**(-1-m)*g/b
    return quad(F,linspace(-14,46,41))
Q=lambda l,m:(one(l,m)+one(m,l))/2
def A(h,h2,lo=-14,hi=60): # h, integral of h, integral of h^2 as functions of b
    return quad(lambda x:(lambda b:(3*(h(b)/b)**2-2*h2(b)/b)/b)(exp(x)),linspace(lo,hi,61))
if __name__=="__main__":
    l=mpf('.5')
    print("forms agree, h=s^-1/2:",Q(l,l),A(lambda b:2*(sqrt(1+b)-1)-b,lambda b:log(1+b)-4*(sqrt(1+b)-1)+b))
    print("h=log s (self-similar):",A(lambda b:(1+b)*log(1+b)-b,lambda b:(1+b)*(log(1+b)**2-2*log(1+b)+2)-2))
    print("h=(log s)^2/2 at its extremum:",A(lambda b:((1+b)*(log(1+b)**2-2*log(1+b)+2)-2)/2,lambda b:((1+b)*(log(1+b)**4-4*log(1+b)**3+12*log(1+b)**2-24*log(1+b)+24)-24)/4,lo=-9,hi=120))
    for w in ['.02','.05','.1','.2','.5','1','1.8242','2','3','5','8']:
        w=mpf(w); c0=re(Q(1j*w,-1j*w)); c2=Q(1j*w,1j*w)
        # drift k + A cos: need cross term c1
        print("w",nstr(w,5),"mean",nstr(c0/2,8),"min/mean",nstr(1-abs(c2)/c0,8),"c2/c0",nstr(c2/c0,6),flush=True)
