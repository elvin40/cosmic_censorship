"""Exterior transfer coefficients between N (x->-inf) and H (x->+inf).
f''=(mu^2/4+U)f, mu=1-lambda, U=-s(s+1)/4 sech^2(x/2) (+ optional bump). Smooth at N: e^{-mu x/2}; at H: a e^{mu x/2}+b e^{-mu x/2}.
Claim: b(mu)b(-mu)-a(mu)a(-mu)=1."""
import mpmath as mp, numpy as np
from scipy.integrate import solve_ivp
def ab(mu,s,bump=0,L=22):
    U=lambda x:-s*(s+1)/4/np.cosh(x/2)**2+bump*np.exp(-(x-.4)**2)
    r=solve_ivp(lambda x,y:[y[1],(mu*mu/4+U(x))*y[0]],[-L,L],np.array([np.exp(mu*L/2),-mu/2*np.exp(mu*L/2)],complex),method='DOP853',rtol=1e-12,atol=1e-14)
    f,g=r.y[:,-1]; return (f/2+g/mu)*np.exp(-mu*L/2),(f/2-g/mu)*np.exp(mu*L/2)
def b_pt(mu,s): return mp.gamma(1-mu)*mp.gamma(-mu)*mp.rgamma(1+s-mu)*mp.rgamma(-s-mu)
for s,bump in ((1,0),(2,0),(2.3,0),(2,.7),(2,-1.5)):
    for mu in (.8j,2j,.2+1j):
        a,b=ab(mu,s,bump); A,B=ab(-mu,s,bump)
        print(f's={s} bump={bump} mu={mu}: |a|={abs(a):.5f} |b|={abs(b):.5f} bb\'-aa\'={b*B-a*A:.7f}', '' if bump else f'closed b={complex(b_pt(mu,s)):.5f} num {b:.5f}')
print('zeros of closed-form b, s=2.3, mu=n-s:',[ (n-2.3, float(abs(b_pt(n-mp.mpf('2.3'),mp.mpf('2.3'))))) for n in range(5)])
# flat closed solutions: smooth at N is purely singular at H (a=0)
for mu in (.37,1.41): print('flat s=2, mu',mu,'b b_partner',b_pt(mu,2)*b_pt(-mu,2))
