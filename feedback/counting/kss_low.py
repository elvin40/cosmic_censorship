"""Rough members: real zeros of kss D(sigma) for sigma in (-1,0.6): admissible class (both ingoing amplitudes zero)."""
import sys; sys.path[:0]=['../../k_selfsimilar']; sys.dont_write_bytecode=True
import numpy as np
from kss import Background,D
from scipy.optimize import brentq
for K in (.05,.1,.2,.3,.32,.33,.335,.34,.36,.4,.45,.48):
    b=Background(K);q=1-K; lo=max(-1,-2*q)+1e-3; S=np.linspace(lo,.6,300); d=D(b,S).real; z=[]
    for i in range(299):
        if d[i]*d[i+1]<0: r=brentq(lambda s:D(b,[s])[0].real,S[i],S[i+1],xtol=1e-9); z.append('%.5f%s'%(1+r,' (pole at lam=K)' if abs(r+q)<1e-4 else ''))
    print('K %.3f match %.0e c %+.3e lam=1-K is %.3f, 2K %.3f | sign changes of D at lam ='%(K,b.match_res,b.c,1-K,2*K),z,flush=True)
