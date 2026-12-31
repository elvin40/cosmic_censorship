"""Axis D=h-(1-x)h_x (growing mode of the weak theorem) against axis h: norm-only half-echo closing and the instantaneous Riccati closing, several weights.
norm-only: needs (g-p)>0 and (g-p)^2/(4 tau sig)>1. inst: s_D=<D^,L D^-D^_t>/N etc. replaced by the map over a short time H/12 (block test on the short map)."""
from blocks import *
WX={'x(1-x)':YQ*(1-YQ),'x^2(1-x)':YQ**2*(1-YQ),'x(1-x)^1.5':YQ*(1-YQ)**1.5,'x^.5(1-x)':YQ**.5*(1-YQ)}
Dax=lambda o,h:h-(1-o.x)*(o.D@h)
def rat(o,P,h0,h1,deg,w,f):
    a,l,Y,X,e=setup(o,P,h0,h1,deg,w,a0=f(o,h0),a1=f(o,h1)); N=fac(o,w); v1=N@hu_(o,h1); R=Y; A=e@R; g=A@a; sig=np.linalg.norm(A-g*a); Rp=R-np.outer(e,A); tau=np.linalg.norm(Rp@a); p=np.linalg.norm(Rp-np.outer(Rp@a,a),2)
    d=(g-p)**2-4*tau*sig; kap=((g-p)-np.sqrt(d))/(2*sig) if d>0 and g>p else np.nan; return (g-p)*abs(g-p)/(4*tau*sig),g-sig*kap,max(cone(a,l,Y,CSG,TS))[0]
def line(nm,o,P,h0,h1,deg):
    for wn,w in WX.items(): r=[rat(o,P,h0,h1,deg,w,f) for f in (lambda o,h:h,Dax)]; print('%-22s %-11s axis h: ratio %.2f forced %.1f cone %+.3f | axis D: ratio %.2f forced %.1f cone %+.3f'%(nm,wn,*r[0],*r[1]),flush=True)
if __name__=='__main__':
    for n in range(5):
        for M,deg in ((48,16),(72,28)):
            o=Ops(M); h,_=bode(ZK[n],o); T,Mm,S,f=ops(o,h)
            for k in (1,2): line('n %d M %d time %dH'%(n,M,k),o,sl.expm((T+Mm)*HE*k),h,h,deg)
    B,St=bgrun(TAGS[0],128,Tend=7.8)
    for T in 4.0+np.arange(12)*HE/12:
        for M,deg in ((64,20),(96,32)): K=kit(B,St,T,M); line('thr T %.2f M %d'%(K['T'],M),K['o'],K['P'],K['h'],-state(B,St,K['T']+HE,M)[1],deg)
