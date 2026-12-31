"""Frozen and full spectrum on a second, different element grid (background interpolated). usage regrid.py NAME STEPS NE K EPS"""
import sys,os; os.environ.setdefault('OMP_NUM_THREADS','2'); sys.dont_write_bytecode=True
import numpy as np; D=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[:]; src=open(D+'/poly.py').read()
sys.argv=['poly.py',A[1],A[2],'8']; src=src.replace("o=dss.X(nx); hs=d['hs']@(s.ev(o.x) if hasattr(s,'ev') else s.o.ev(o.x)).T; f,L=dss.rhs(o,hs,True); b,g,gb=dss.geo(o,hs); G=g/gb[:,-1:]; B=gb/gb[:,-1:]; xi=np.r_[0,1/o.x[1:]]; Th=np.eye(nx)-o.Am",
"import full; o=full.S(9,%s,%s,%s,X1=1.); nx=o.nx; hs=d['hs']@(s.ev(o.x) if hasattr(s,'ev') else s.o.ev(o.x)).T; f,L=o.rhs(hs,True); _,G,B=o.fields(hs); xi=o.xi; Th=np.eye(nx)-o.A"%tuple(A[3:6])).replace("(B-o.x)[:,:,None]*o.D","np.where((B-o.x>=0)[:,:,None],(B-o.x)[:,:,None]*o.D,(B-o.x)[:,:,None]*o.DL)").replace("sys.path[:0]=[D+'/../no_mode'","sys.path[:0]=[D+'/../ladder',D+'/../no_mode'").replace("print(nm,'poly nx'","print(nm,'elements nx'")
assert 'full.S' in src and 'o.DL' in src; exec(compile(src,'regrid','exec'))
