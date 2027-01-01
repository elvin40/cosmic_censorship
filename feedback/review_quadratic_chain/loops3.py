"""(J3) with the code of the report (moving.py, 40 or 50 splines) on solution 1, 2 and the control loops, entry time given; NQ=1: quotient by V_x switched off in every frame. usage: loops3.py tau_e m names"""
import os,sys; sys.dont_write_bytecode=True; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+'/../quadratic_join',D+'/../quadratic_passage']; A=sys.argv[1:]; sys.argv=['x']
import numpy as np, quad, base, join
if os.environ.get('NQ'):
    class Q0(quad.Fr):
        def __init__(s,*a,**k): super().__init__(*a,**k); s.e=0*s.e; u=s.r*s.f['hx']; s.nh=np.linalg.norm(u); s.u=u/s.nh
    class W0(join.Fw):
        def __init__(s,*a): super().__init__(*a); s.e=0*s.e; u=s.r*s.f['hx']; s.nh=np.linalg.norm(u); s.u=u/s.nh
    quad.Fr=base.Fr=join.Fr=Q0; join.Fw=W0; base.Hp.proj=lambda s,k,q:0.
sys.argv=['moving.py','96','2',A[0],A[1]]+A[2:]; print('quotient',not os.environ.get('NQ')); exec(open(D+'/../quadratic_join/moving.py').read())
