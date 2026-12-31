# constants of Theorem 6 at q^2=0.14
import math
q2=.14;g=math.exp(q2/8);z3=1.2020569031595942;m1=math.pi**2/6+2*z3
bx=g/12;bxx=g/4;sl=2*bx+bx/2+bxx/2;gr=(1-sl*q2)**-.5
c=g+bx*q2+bx*q2;E=2*bx+c*(5-m1)+c+bx
p=c*gr/(1-E*q2);i=g*(2+q2/4);Z=i*(m1-2)+i/2*m1
print('slope',sl,'growth',gr,'c',c,'E',E,'grad const',p,'Z',Z,'R/T >=',2/g-p*Z*q2)
