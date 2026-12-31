"""Value J(t) of the image just outside a narrow bump next to C, per unit of transported mass, for long times: J'=c_C-(1-a_C)J, periodic solution. c for p and tau (see diag.py). J<0 at some phase: the cone u>=0 is not invariant over any long time that ends at this phase."""
from count import *
def J(c,a,t):
    P=t[-1]; I=np.r_[0,np.cumsum(.5*((1-a)[1:]+(1-a)[:-1])*np.diff(t))]; f=np.exp(I)*c; Q=np.r_[0,np.cumsum(.5*(f[1:]+f[:-1])*np.diff(t))]; j0=Q[-1]*np.exp(-I[-1])/(1-np.exp(-I[-1])); return np.exp(-I)*(j0+Q)
for nm in ('s1B','s2B','s3B','s4C','s5B','d21B','d31B','d41B','d51B','d61B','d32B','k13','half','loop3','loopb'):
    b=BG(nm,'O'); t=np.linspace(0,b.H,b.n+1); th,a=b.th[:,-1],b.a[:,-1]; o=[]
    for v,c in (('p',3*((1+a)*th**2-a)),('tau',2*(1+a)*th**2-1)): j=J(c,a,t); o.append('%s: c_C in [%.2f,%.2f], J in [%.2f,%.2f], J<0 at %.0f %% of the phases'%(v,c.min(),c.max(),j.min(),j.max(),100*(j<0).mean()))
    print('%-6s theta_C in [%.2f,%.2f] '%(nm,th.min(),th.max()),' | '.join(o),flush=True)
