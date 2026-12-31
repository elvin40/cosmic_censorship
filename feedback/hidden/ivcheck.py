"""Interval check (mpmath iv) of sqrt(G)*theta_+ = q W_r/W + q' - q^2 W_eta/W - (1-q^2) D, q=rho/R, eta=1, subdivision of [0,R]."""
from mpmath import iv
iv.dps=20
def up(kind,p,R,N=6000):
    m=-9
    for k in range(N):
        r=iv.mpf([k,k+1])*R/N; q2=(r/R)**2
        if kind=='eps': D=1+3/(1+iv.mpf(p)**2*r**6); We=iv.mpf(1); qWr=iv.mpf(1)/R
        else:
            j=p; from math import comb
            # W = sum over odd k of 2C(2j,k) rho^k ; rho W_r/W, W_eta/W = 2j - rho W_r/W
            num=sum(comb(2*j,i)*i*r**(i-1) for i in range(1,2*j,2)); den=sum(comb(2*j,i)*r**(i-1) for i in range(1,2*j,2))
            rw=num/den; We=2*j-rw; qWr=rw/R; D=We          # D>=W_eta/W, proved
        t=qWr+iv.mpf(1)/R-q2*We-(1-q2)*D; m=max(m,float(t.b))
    return m
for e in ('0','0.3','1','5','50'): print('g_eps',e,'R=3: upper bound of sqrt(G)theta_+ on [0,3]:',up('eps',e,3))
for j in range(1,9): print('g_j',j,'R=2j+1: upper bound:',up('j',j,2*j+1))
