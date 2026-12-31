"""Behavior of X on the singular curves, noncritical background of nonlin.py: X finite and grad(phi_u).grad X=0 on phi_u=0; X ~ 1/s on A=0; dm regular."""
import sys; sys.argv=['x']; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from nonlin import *
eps=1e-4;U0=.5;us=U0+du*np.arange(-3,4);S=[run(prof(.25,e),us) for e in (0,eps,-eps)]
def at(i,r):
    F=[fld(S[k][i],r) for k in range(3)];a,c,d=F; AA=(a[5]*a[2]-a[3])/a[4]; return ((c[0]-d[0])-(c[1]-d[1])/(r*r*AA))/(2*eps),a[3],AA,a[5],(c[1]-d[1])/2/eps
c7=np.array([-1,9,-45,0,45,-9,1])/60/du
Rm=min(s[1] for q in S for s in q); r=np.linspace(.35,.6,2001)*Rm
X,pu,A,gb,dm=at(3,r); i=np.where(pu[1:]*pu[:-1]<0)[0][0]; r0=r[i]-pu[i]*(r[i+1]-r[i])/(pu[i+1]-pu[i])
for d in (0.,.05,-.05):
    q=np.array([r0+d*Rm]); h=2e-3; dr=lambda j:(at(3,q-2*h)[j]-8*at(3,q-h)[j]+8*at(3,q+h)[j]-at(3,q+2*h)[j])/(12*h); dU=lambda j:sum(c7[k]*at(k,q)[j] for k in range(7))
    g_=at(3,q)[3]; t=[g_*dr(1)*dr(0),-dr(1)*dU(0),-dU(1)*dr(0)]; print('r-r0=%+.2fR: X=%+.4f, grad(phi_u).grad X = %+.2e, sizes of its terms'%(d,at(3,q)[0][0],sum(t)[0]),np.round([x[0] for x in t],3))
j=np.where(A[1:]*A[:-1]<0)[0][0]; rz=r[j]-A[j]*(r[j+1]-r[j])/(A[j+1]-A[j]); print('at A=0: X*(r-rz) at distances 1e-2,1e-3,1e-4:',[float(at(3,np.array([rz+d]))[0][0]*d) for d in (1e-2,1e-3,1e-4)],'dm there %.3e'%at(3,np.array([rz]))[4][0])
