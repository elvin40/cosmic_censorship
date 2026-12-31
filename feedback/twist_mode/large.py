"""Outline prediction for k=-j^2 -> -inf: rate_N = j TV/P - (nu+1/2) log j/(P/2) + O(1), nu=2N/3 (N=1 leads: 7/6). j>16 is not resolved by the polynomial grids (rounding), so extrapolate slopes from j<=16."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/../relative_phase')
import numpy as np, normal as N
from scipy.special import rgamma
from normal import dss
h,x,P,ev=N.load('1'); o=dss.X(96); t=np.linspace(0,P,40001); sg=abs(np.diff((N.BG(h,x,P).on(o,ev).h(t)@o.A(1.).T)[:,0])).sum()/P
print('sigma=TV/P %.6f; 1/Gamma(-2N/3), N=0..4:'%sg,np.round(rgamma(-2*np.arange(5)/3),4))
J=4*2**(np.arange(5)/2); T=[]
for nx,m in ((128,2000),(176,2000)):
    d=[]
    for j in J:
        op=N.Op(nx,0); w=np.linalg.eigvals(N.flow(op,N.BG(h,x,P).on(op.o,ev),-j*j,m)); d.append((j*sg-np.log(abs(w).max())/(P/2))*P/2)
    s=np.diff(d)/np.diff(np.log(J)); q=1/np.sqrt(J[1:]*J[:-1]); e=s[1:]-(s[:-1]-s[1:])/(q[:-1]-q[1:])*q[1:]
    print('nx',nx,'deficit*P/2',np.round(d,4),'| slopes',np.round(s,4),'| extrapolated in 1/j',np.round(e,3),'| predicted 1.1667',flush=True)
    assert abs(e[-1]-7/6)<.05
