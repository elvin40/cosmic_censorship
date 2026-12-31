"""Referee checks for INTERIOR.md. Run: ../rigor/.venv/bin/python check.py
1 j>0 in ball arithmetic (Arb), own grid; 2 Weyl component of solution 1 (needed for the non-sphericity test) and formula j by differentiation of R; 3 exponent table."""
import os,sys
os.environ['OMP_NUM_THREADS']='1'; sys.dont_write_bytecode=True; sys.path.insert(0,'../rigor')
import numpy as np, flint
from flint import arb,arb_mat
from rt import load_refa
flint.ctx.prec=90
mu,C=load_refa('../rigor/ref/RefA.dat'); M,N=C[1].shape
W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2))
D=(C[1]-C[2])*(1-(-1.)**np.arange(N))*W          # exact in double: dyadic data, integer factors
nz=[n for n in range(N) if abs(D[:,n]).any()]; ms=[m for m in range(M) if abs(D[m]).any()]
nt,nx=301,1201; pi=arb.pi()
A=arb_mat([[(pi*(m*t)/nt).cos() for m in ms]+[-(pi*(m*t)/nt).sin() for m in ms] for t in range(nt)])     # tau=2 pi t/nt, factor m tau/2
B=arb_mat([[arb(float(D[m,n].real)) for n in nz] for m in ms]+[[arb(float(D[m,n].imag)) for n in nz] for m in ms])
X=arb_mat([[(pi*(n*x)/(2*(nx-1))).cos() for x in range(nx)] for n in nz]); F=A*B*X
xi=[(pi*x/(2*(nx-1))).cos() for x in range(nx)]; m0=arb(mu)
low=min(float((1-xi[x]*F[t,x]/(2*m0)).lower()) for t in range(nt) for x in range(nx))
c=[[abs(arb(float(D[m,n].real)))+abs(arb(float(D[m,n].imag))) for n in nz] for m in ms]
Lt=sum((c[i][k]*m/2 for i,m in enumerate(ms) for k in range(len(nz))),arb(0)); Lx=sum((c[i][k]*(n+1) for i in range(len(ms)) for k,n in enumerate(nz)),arb(0)); S=sum((q for r in c for q in r),arb(0))
g=(Lt*pi/nt+Lx*pi/(4*(nx-1)))/(2*m0); dmu=arb(43)/2**40+arb(10)**-15; e=(arb(4)/2**25+S*dmu/m0)/(2*(m0-dmu))
print('ball arithmetic: grid min',low,'grid loss',g.str(6),'reference',e.str(3),'=> j >=',float((arb(low)-g-e).lower()))
# 2: G = R^2 * box log R (flat 2-metric); conformally flat iff (d_X^2-d_T^2) log R = -1/R^2 . w=1+R^2(dXX-dTT)logR is proportional to Psi_2 R^2.
k=2.5e-3
def ev(c,t,x): return (np.exp(.5j*np.outer(t,np.arange(M)))*((c*W)@np.cos(np.outer(np.arange(N),np.arccos(x)))).T).sum(1).real
def logR(T,X):
    xi=-X/T; tau=-np.log(-T)/mu; q=(ev(C[0],tau,xi)-ev(C[1],tau,xi)+ev(C[1],tau,-xi))/2   # xi*Q
    return np.log(mu*X/(mu+xi*q))
rng=np.random.default_rng(0); xi0=rng.uniform(.3,.97,40); T=-np.exp(-mu*rng.uniform(0,2*np.pi,40)); Xv=-xi0*T
L=logR(T,Xv); d2=lambda a:(np.array(a[0])-2*L+a[1])/k**2
w=1+np.exp(2*L)*(d2([logR(T,Xv+k),logR(T,Xv-k)])-d2([logR(T+k,Xv),logR(T-k,Xv)]))
j=1-xi0*(ev(C[1]-C[2],-np.log(-T)/mu,xi0)-ev(C[1]-C[2],-np.log(-T)/mu,-xi0))/(2*mu); jn=Xv*(logR(T,Xv+k)-logR(T,Xv-k))/2/k
print('formula (3.1) against differentiation of log R: max error %.1e'%abs(j-jn).max()); print('Weyl component w: min %.3f max %.3f median |w| %.3f'%(w.min(),w.max(),np.median(abs(w))))
a=.38614472517241373
for k_ in (3,4,5): print(k_,'scalar %.3f system %.3f'%(a-(k_-1.5)*(1-a),3*a-(k_-1.5)*(1-a)))
print('threshold k: scalar %.3f system %.3f'%(1.5+a/(1-a),1.5+3*a/(1-a)))
