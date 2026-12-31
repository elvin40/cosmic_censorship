"""phi_r>=0 / h'>=0 alone is not preserved: h=A tanh(4r) on [0,1]; min of h' relative to max, at several N."""
import numpy as np
from evo import Ops
from convex import mind
for N in(32,64,96):
    o=Ops(N);d=mind(o,[3*np.tanh(4*o.x)],[1.],umax=.6,mumax=.9);print(N,d['end'],d['u'],d['single'])
