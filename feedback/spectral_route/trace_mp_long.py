"""Rates of K=1/3, K=0.576, and two polynomials at higher resolution. usage: trace_mp_long.py"""
import sys; sys.dont_write_bytecode=True
from trace_mp import *
mp.mp.dps=75
for nm,ns in (('K1',(96,)),('K2',(64,80)),('.5x-2x3',(56,)),('1.5x-3x2+x3',(56,))):
    for n in ns:
        w,a,T=rates(n,nm); print(nm,n,'a_C',mp.nstr(a,10),'T1',mp.nstr(T,14),[mp.nstr(mp.mpc(q),6) for q in w[:12]],flush=True)
