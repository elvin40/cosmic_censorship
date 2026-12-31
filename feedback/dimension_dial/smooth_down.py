"""Follow members 0,1,2 of the q=2 (six-dimensional) smooth family down to q=0 on the analytic branch."""
import sys; from smooth import *
import modes
cT,q1,dq,N=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
p0,k,o0,d,r=modes.solve(cT,N,1.05)
# their V=-exp(2psi/k), psi=k chi' ; mine V=-k2 exp(2chi): chi=chi'-log(k)
o=mk(N,o0[0][-1],min(1.,.5/np.sqrt(1+abs(cT)))); p=p0/k-np.log(k)
track(2.,q1,dq,N,p,o)
