"""Outcome reversal for target curvature -4 (5+1 vacuum on T^2): base x=s*phi (phi of kneg.py), twist tanh(2n)=eps e^{-2x} on the first cone. The twisted map is the one-field datum L(x), dL=sqrt(n_x^2+cosh^2 2n)dx. Threshold in s (end of the regular interval, first trapped)."""
from kneg import *
Q=[1.0,.143,.091,1.999,.606,.215]
def pv(s,v,ep):
    p=phi(v,Q);p=s*(p-p[0]);n=np.arctanh(ep*np.exp(-2*p))/2;mid=(n[1:]+n[:-1])/2;d=np.diff(p);L=np.r_[0,np.cumsum(np.sqrt(np.diff(n)**2+(np.cosh(2*mid)*d)**2))];return [np.gradient(L,v,edge_order=2)]
for N in (401,801):
    for ep in (0.,.1,.2,.4,.6): print(N,'eps',ep,'threshold s: regular up to %.6f, trapped from %.6f'%nf.thr(lambda s,v:pv(s,v,ep),1.,N,.1,1.6,1e-6),flush=True)
for N in (401,801,1601): print(N,'s=0.85: eps=0 ->',nf.cls(np.linspace(0,1,N),pv(.85,np.linspace(0,1,N),0.))[0],' eps=.6 ->',nf.cls(np.linspace(0,1,N),pv(.85,np.linspace(0,1,N),.6))[0])
