"""Resolution test of the critical mean near k/<zeta^2>=1.03."""
import sys; sys.path.insert(0,'.')
from phase import *
import warnings; warnings.filterwarnings('ignore')
if __name__=='__main__':
    for A,k in ((.4,.2110),(.4,.2126),(.4,.2130),(.5,.29),(.5,.30),(.3,.1015),(.3,.1022)):
        print(A,k,'ratio %.4f'%(k/(k*k+A*A)),[(n,s0,run(k,A*2**.5*np.cos(2*np.pi*grid(n,P0)/P0),P0,s0=s0,rtol=1e-10,atol=1e-12,smax=60)[0]) for n in (48,96,160) for s0 in (1e-4,1e-6)],flush=True)
