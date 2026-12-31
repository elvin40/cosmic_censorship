"""Largest value of int_0^1 |u(t,t e)|^2 dt over scalar free half-waves with ||u||_{H^1}<=1 (u = first derivative of the metric), frequencies in [1,N].
T T* kernel on the light ray: k_N(s)=2 pi int_1^N (1-exp(-2 i r s))/(i r s) dr. A lower bound for the best constant of ell^2 <= C K."""
import numpy as np
from scipy.special import sici
pre=None
for N in (8,16,32,64,128,256,512):
    n=6*N; t=(np.arange(n)+.5)/n; s=t[:,None]-t[None,:]; a=abs(s)+(s==0)
    S1,C1=sici(2*N*a); S0,C0=sici(2*a)
    k=2*np.pi*((S1-S0)/a - 1j*np.sign(s)*(np.log(N)-(C1-C0))/a); k[s==0]=4*np.pi*(N-1)
    lam=np.linalg.eigvalsh(k/n)[-1]
    print(f'N={N:4d}: best constant {lam:8.3f}', '' if pre is None else f'increase per octave {lam-pre:.3f}'); pre=lam
print('theorem: loss (1+ell)^2 ; gain of high frequencies: sum over nu=2^j>=M of nu^{-1/250} is finite, and with |V| only (no gain) the sum over nu<=N grows like log N')
