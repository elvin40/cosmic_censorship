"""Data: phi = x*slow + B*pulse; slow = 1/2 log((r^2+eps^2)/(r^2+A^2)), pulse = tanh((r-c)/sig). h=(r phi)'. h - h(center) on jets. grid: rays spread over log scales and at the pulse."""
import sys;sys.path.insert(0,'<repo>/feedback/refcode');from ref import *
def grid(N,eps,c,sig,f=.3,R=1.):
    F=lambda v:(1-f)*np.arcsinh(v/eps)/np.arcsinh(R/eps)+f*(np.arcsinh((v-c)/sig)+np.arcsinh(c/sig))/(np.arcsinh((R-c)/sig)+np.arcsinh(c/sig))
    x=np.linspace(0,1,N);lo=np.zeros(N);hi=np.full(N,R)
    for _ in range(250): m=(lo+hi)/2;q=F(m)<x;lo=np.where(q,m,lo);hi=np.where(q,hi,m)
    v=hi;v[0]=0;v[-1]=R
    return v,1/((1-f)/np.arcsinh(R/eps)/np.hypot(v,eps)+f/(np.arcsinh((R-c)/sig)+np.arcsinh(c/sig))/np.hypot(v-c,sig))/(N-1)
def th(v,eps,A,c,sig):
    """theta = r phi_r for the slow part and the pulse, and h - h(0)"""
    a=v*v/(v*v+eps*eps)-v*v/(v*v+A*A);sl=.5*(np.log1p((v/eps)**2)-np.log1p((v/A)**2))
    t=np.tanh((v-c)/sig);b=v/sig*(1-t*t);return a,b,a+sl,b+t+np.tanh(c/sig)
