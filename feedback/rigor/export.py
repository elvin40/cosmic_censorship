"""refined pkl -> float npz"""
import sys
from refine import *
d=pickle.load(open(sys.argv[1],'rb')); np.savez(sys.argv[2],mu=float(Fr(d['mu'],2**d['e'])),C=tofloat(d['w'],d['e']))
