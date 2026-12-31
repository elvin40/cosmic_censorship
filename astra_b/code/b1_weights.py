"""NUMERICAL check of the dimensionless coefficients in B_EXTERIOR §2–3."""
from math import sqrt
from pathlib import Path

def check(delta, K=48):
    # V=1. Common exponential and U^delta removed before testing.
    smallest = float("inf")
    worst = 0.
    for step in range(2401):
        x=10**(-step/100)
        r=(1+x)/2
        w=[1,1,x,x*x]
        bulk=[0.]*5
        for i,n in enumerate([0,0,1,2]):
            damping=K*x**.25/4
            bulk[i]+=w[i]*((delta+n+damping)/x-i/r)
            bulk[i+1]+=w[i]*(damping+(3-i)/r-(2-n))
        d=[1/x,1/x,1,x,x**2.25]
        smallest=min(smallest,*(b/t for b,t in zip(bulk,d)))
        adj=[w[i]/sqrt(d[i]*d[i+1]) for i in range(4)]
        far=[w[i]*c/sqrt(d[j]*d[k]) for i,j,k,c in [
            (0,0,2,sqrt(x)),(1,1,3,sqrt(x)),(2,2,4,sqrt(x)),
            (1,2,0,1),(2,3,1,1),(3,4,2,1)]]
        for val,pow8 in zip(adj+far,[8,4,4,3,8,4,3,4,8,7]):
            worst=max(worst,abs(val/x**(pow8/8)-1))
    assert smallest>0 and worst<1.e-12
    return f'NUMERICAL,{delta},{K},2401,{smallest:.9g},{worst:.3g}\n'

with Path(__file__).with_suffix('.csv').open('w') as out:
    out.write('label,delta,K,samples,min_bulk_ratio,max_relative_power_error\n')
    for delta in [0.001,0.01,0.2,0.5,0.99]:
        out.write(check(delta))
        out.flush()
