"""Polar l=1: X=0 (no traceless shear for l=1), F=s^2 f, center on a geodesic (u=O(s^3)). Rates per -log r_C. usage: l1.py"""
import polar; from polar import *
polar.BR=('bp','np')
class S1(Sys):
    def gen1(a,sg):
        s=a.s; n=a.n; I=np.eye(n); L=2.; k=2; g=bg(sg,s); q,mh,be,bn=g['q'],g['mh'],g['bp'],g['np']; nn=bn/be; d=np.diag; th=a.th; Tk=th+k*I; b_=d(be); N_=d(nn); Q=d(q); dn=th@nn; Is=d(1/s)
        TF=Tk; B=np.linalg.solve(Tk-b_,N_@(TF-b_)); y=np.linalg.solve(Tk+b_,2*N_@(TF-b_)-4*b_@B+4*b_@N_)
        # y=O(s^3): write u=s^3 u1: (th+3-1-be)u1=(q/2) y/s
        u1=np.linalg.solve(th+2*I-b_,Q@Is@y/2); u=d(s)@u1
        RV=Q/2@((2+L)*B)-2*L*b_@u-L/4*Q@y; V=np.linalg.solve(Tk-I+b_,RV); sV=RV+(I-b_)@V
        sF=-d(q/4*(L+mh))+.5*(d((2*be-1)*nn)@V+N_@sV+d(dn)@V-d(be*nn)@V)+L/2*b_@N_@u
        return Is@d(1-s)@Tk+P0*I+Is@np.linalg.solve(th+(k-1)*I,I)@sF
    def spec(a,steps=80,smin=-1.6):
        Y=np.eye(a.n); h=2*np.pi/steps
        for i in range(steps): A1,A2=[a.gen1((i+.5+e)*h)*mu for e in (-np.sqrt(3)/6,np.sqrt(3)/6)]; Y=sl.expm(h/2*(A1+A2)+np.sqrt(3)/12*h*h*(A2@A1-A1@A2))@Y
        w,v=np.linalg.eig(-Y); Vi=np.linalg.inv(a.V); c=abs(Vi@v); tail=c[-a.n//4:].max(0)/c.max(0); i=np.argsort(-abs(w)); return [(round(np.log(abs(w[j]))/K,4),round(abs(np.angle(w[j]))/np.pi,4),'%.0e'%tail[j]) for j in i if tail[j]<1e-3 and w[j].imag>-1e-12][:8]
for n in (24,32,40,50): print(n,S1(n).spec(),flush=True)
