from pinned import *
for K in (.1,.2,.25,.3,.32):
    for N in (64,96,128): print(f'K={K} l=2 N={N} 1-K={1-K:.3f}', top(pinned(K,2,N),4),flush=True)
for l in (6,10,16):
    print('l',l,'K=.2',top(pinned(.2,l,64),2))
