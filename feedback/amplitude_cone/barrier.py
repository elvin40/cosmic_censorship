"""Certified check of the barrier inequality for 1/2<=K<=11/20, 0<p<=p0: with D(p)=(eps(1+eta p)/N0)^2+p^3/z0, b=D^{-1/2}, u=p b:
 J := p(1+pQ(u)) D'/(2 D) - [N(u)+uQ(u)]/b + eps > 0. In powers: divided by p+theta, theta=(p^3/z0)/D. Also a hand-type lower bound."""
from flint import arb,ctx
ctx.prec=80
P0,ETA,Z0=arb('0.013'),arb(40),arb('0.05'); H=lambda a,b:arb(a).union(arb(b))
# hand bound: J >= p*A + theta*B - C sqrt(p theta); positive if A,B>0 and 4AB>C^2
iK=arb(2); eps=arb(11)/9-1; A=ETA*(1/(1+ETA*P0)-eps)-(4*iK+6); B=arb('1.5')-ETA*P0/(1+ETA*P0)-2*iK*Z0; C=(1+iK)*P0/Z0.sqrt()+(5*iK+4)*Z0.sqrt()
print('A',A,'B',B,'C',C,'4AB-C^2',4*A*B-C*C); assert A>0 and B>0 and 4*A*B>C*C
# slope at p=0: b'(0)=-eta A1 < A2=-(4/K+6)A1/(1-eps)
assert ETA>(4*iK+6)/(1-eps); print('slope condition holds: eta=40 >',(4*iK+6)/(1-eps))
# independent direct sampling of J in floating point
import numpy as np
m=9e9
for K in np.linspace(.5001,.55,40):
    q=1-K;e=K/q-1;N0=1+1/K
    for p in np.geomspace(1e-9,.013,400):
        D=(e*(1+40*p)/N0)**2+p**3/.05; Dp=2*(e*(1+40*p)/N0)*e*40/N0+3*p*p/.05; b=D**-.5;u=p*b; w=1+u; N=w*(w*w/K+2*w-1); Q=1+2*w+w*w/K; J=p*(1+p*Q)*Dp/2/D-(N+u*Q)/b+e; m=min(m,J/(p+p**3/.05/D))
print('sampled min of J/(p+theta): %.3f'%m)
