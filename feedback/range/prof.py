"""Five test profiles (R, h, h'). Initial cone: r = label."""
import numpy as np
def G(v,c,w): return np.exp(-((v-c)/w)**2)
P={
 'linear': (1.0,lambda v:v+0., lambda v:1.+0*v),
 'pulse':  (3.0,lambda v:v*G(v,1.2,.35), lambda v:G(v,1.2,.35)*(1-2*v*(v-1.2)/.35**2)),
 'pair':   (4.0,lambda v:G(v,1,.3)-.55*G(v,2.2,.5), lambda v:-2*(v-1)/.09*G(v,1,.3)+.55*2*(v-2.2)/.25*G(v,2.2,.5)),
 'packet': (3.0,lambda v:np.sin(6*v)*G(v,1.5,.6), lambda v:(6*np.cos(6*v)-2*(v-1.5)/.36*np.sin(6*v))*G(v,1.5,.6)),
 'step':   (2.0,lambda v:.5*(1+np.tanh((v-1)/.1)), lambda v:5/np.cosh((v-1)/.1)**2),
}
