"""Shared: background run, half-echo map, gauge-invariant fields. Uses ../delay_direction (unchanged)."""
import sys,os; H0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H0+'/../delay_direction',H0+'/..']; sys.dont_write_bytecode=True
from spectrum import *
TAGS=('200_0.35_3.0','200_0.6_3.5')
def bgf(o,h,R):                              # node values: phi,phi_r,phi_u,A,g,gb,mu
    b,g,gb=o.geo(h); ph=o.A@h; ht=(0.5*gb*(o.D@h)+0.5*o.x*(o.B@g)*b)/R; pu=o.A@ht; pr=b/R; return ph,pr,pu,(gb*pr-pu)/g,g,gb,1-gb/g
def pert(o,h,R,D):                           # dphi, dm (columns) at fixed (u,r)
    b,g,gb=o.geo(h); db=o.B@D; dg=g[:,None]*(o.J@(2*(o.x*b)[:,None]*db)); dgb=o.A@dg
    return o.A@D,-(o.x*R/2)[:,None]*(dgb/g[:,None]-(gb/g**2)[:,None]*dg)
def Vof(o,h,R,D):
    f,n=pert(o,h,R,D); A=bgf(o,h,R)[3]; return n-((o.x*R)**2*A)[:,None]*f
