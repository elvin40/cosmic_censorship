from modes import *
import sys
for K in (.05,.1,.2,.3,1/3,.5761319757,.6968790018,.7655895725,.8093510178):
    for N in (24,40,56):
        S=setup(K,N)
        for l in (2,3,4): print(f'K={K:.4f} N={N} l={l} polar {top(polar(K,l,N,S))} | axial {top(axial(K,l,N,S),3)}',flush=True)
