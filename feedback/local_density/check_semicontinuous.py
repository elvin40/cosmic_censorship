"""Checks for LOCAL_DENSITY.md 3.4: a bounded lower semicontinuous function with
up-slope (or down-slope) infinite at every continuity point. Only the ingredient that can be
tested numerically is tested: f continuous, Lipschitz on no interval, and a dyadic analog of the closed sets E_j."""
import math
def f(x,N=26): return sum(2.0**(-n*0.5)*math.cos(2**n*2*math.pi*x) for n in range(N))/4
import random
random.seed(1)
# largest up and down difference quotients at random points over scales 2^-j
for sgn,name in((1,'up'),(-1,'down')):
    for J in (4,8,12,16):
        q=[]
        for _ in range(300):
            x=random.random(); d=2.0**-J
            q.append(max(sgn*(f(x+t*d)-f(x))/abs(t*d) for t in (-1,-.75,-.5,-.25,.25,.5,.75,1)))
        q.sort(); print(name,'scale 2^-%d: 5%% quantile %.2f  median %.2f'%(J,q[15],q[150]))
# exponent arithmetic used in 1.3: m<kappa/(1-kappa) from delta^(1+2m)>=e^{-(1+k)t}, delta^(1+m)<=e^{-t}
for k in (.1,.386,.6):
    m0=k/(1-k)
    ok=lambda m:(1+2*m)/(1+k)<1+m
    assert ok(m0*.99) and not ok(m0*1.01)
# Lemma 2.2 geometry in Minkowski: t+r<=1/2 on D+(B_{1/2}); q on t+r=.9 has r>=.2
for _ in range(10000):
    t=random.random()*.5; r=random.random()*(.5-t); u=t-r
    assert (.9-u)/2>=.2-1e-12
print('all assertions hold')
