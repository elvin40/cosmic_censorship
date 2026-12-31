"""Mean over central time T_c=-log|u| of 1+sqrt(3(k^2-1)_+), k=|d phi_c/dT_c|, and the largest 2m/r inside the past cone"""
import sys; sys.dont_write_bytecode=True
from survey import *
for nm,f in (('s3B',D+'/../cone_long_period/st/s3B.npz'),('s4C',D+'/../cone_long_period/st/s4C.npz'),('s5B',D+'/../cone_long_period/st/s5B.npz')):
    s,h,H=load(f); g,lz,v=clock(s,h,H); t=g*H; T=t-lz; k=abs(mis(t,v,k=5).derivative()(t)/mis(t,T,k=5).derivative()(t)); G=max((1-1/s.o.fields(q)[1]*s.o.fields(q)[2]).max() if 0 else (1-s.o.fields(q)[2]/s.o.fields(q)[1]).max() for q in np.array_split(s.at(h,g[::8]),8))
    print(nm,'mean of 1+sqrt(3(k^2-1)_+) over T_c: %.3f | share of T_c with k<1: %.3f, times H: %.2f | max 2m/r inside %.4f'%(np.trapezoid(1+np.sqrt(3*np.maximum(k*k-1,0)),T)/H,np.trapezoid((k<1)*1.,T)/H,np.trapezoid((k<1)*1.,T),G))
