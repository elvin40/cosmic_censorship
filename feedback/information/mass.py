"""Check al*(Omega(X,h) - Xi_u*dXi) = dM with X = u-derivative of the solution (Bondi mass generates Bondi time)."""
from flux import *
for al,sig,A,p in ((1.,False,.4,0),(.3,True,.3,1)):
    g=G(128,2.); r=np.where(np.isfinite(g.r),g.r,1e6); e=1e-30
    f=A*r*r*np.exp(-(r-1)**2)+.1*r/(1+r)*(r/(1+r) if sig else 1); h=r**p*H1(r)+r**(1+p)/(1+r)**(1+p)
    o,_,_,_,M=rhs(f+1j*e*h,g,al,sig,True)
    X=o.real; print('al',al,'sigma',sig,' dM=%.12f'%(M.imag/e),' al*(Omega(X,h)-Xi_u dXi)=%.12f'%(al*(omega(X,h,g)-X[-1]*h[-1])))
    assert abs(M.imag/e-al*(omega(X,h,g)-X[-1]*h[-1]))<1e-6
