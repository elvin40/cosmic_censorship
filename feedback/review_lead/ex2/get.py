import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from load import *
s,u=load(sys.argv[1]); x=np.r_[0,np.linspace(.002,1,500)]; o=sample(s,u,x); np.savez('../sec48.npz',x=x,h=o[0],ph=o[1],G=o[2],B=o[3],H=u[-1]); print(o.shape,u[-1],s.nt)
