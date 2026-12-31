import sys,json;AR=sys.argv[1:];sys.argv=['x','0','0',AR[0]]
import opt2;from opt2 import *
np.set_printoptions(precision=3,suppress=True,linewidth=220)
a=json.loads(AR[1]);ms=np.arange(1,10.1,.75)
for N in (801,1601):
    t=table(N,a,ms)
    if t is None: print('sing');continue
    q,o,k=t;o=o*10**(.252*ms)[:,None]
    for z in map(float,AR[2].split(',')):
        j=int(np.argmin(abs(q-VC-z)));print(N,'Z',Z,'z %.3g K(1e-10) %.4f K(.1) %.4f'%(z,k[-1][j],k[0][j]),'kappa*e^.252*z^2',o[:,j]*10**(-.252*ms)*z*z,flush=True)
