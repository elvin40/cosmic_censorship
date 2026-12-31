from chk_qprime import fmpq
from math import comb
def poly(ns,a):
    co=[fmpq(0)]*(max(ns)+1)
    for n,x in zip(ns,a):
        for k in range(n+1): co[k]+=fmpq(x)*comb(n,k)*(-1)**k
    return co
