"""Ball arithmetic (Arb): lower bound for w = r^2 C_{theta phi theta phi} = -2 r^2 Psi_2 of solution 1, and for 1-2m/r on C.
w = 2m/r + r^2 |grad phi|^2/3, 1-2m/r = (mu-xi w2^+)(mu-xi w2^-)/q^2, r^2|grad phi|^2 = xi^2 w4^+ w4^-/q^2, q = mu+xi^2 Q = mu+xi(w1-w2-w2^+)/2, w_i^+ = -P w_i, w_i^- = w_i.
Data: file of Reiterer-Trubowitz, their proved error 2^-25 per field sum norm, |mu-mu_A| <= 43*2^-40+1e-15. Run: ../rigor/.venv/bin/python weyl.py"""
import os,sys
os.environ['OMP_NUM_THREADS']='1'; sys.dont_write_bytecode=True; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../rigor')
import numpy as np, flint
from flint import arb,arb_mat
from rt import load_refa
flint.ctx.prec=90
mu,C=load_refa(H+'/../rigor/ref/RefA.dat'); M,N=C[0].shape; W=np.outer(np.where(np.arange(M)==0,1,2),np.where(np.arange(N)==0,1,2)); s=(-1.)**np.arange(N)
nt,nx=241,601; pi=arb.pi(); xmin=arb('0.3'); th1=xmin.acos()
ms=np.arange(M); T=arb_mat([[(pi*(int(m)*t)/nt).cos() for m in ms]+[-(pi*(int(m)*t)/nt).sin() for m in ms] for t in range(nt)])   # tau=2 pi t/nt
th=[th1*x/(nx-1) for x in range(nx)]; X=arb_mat([[(th[x]*n).cos() for x in range(nx)] for n in range(N)]); xi=[t.cos() for t in th]
def field(c):                                                                      # value on the whole cell around each grid point, true solution
    c=c*W; g=T*arb_mat([[arb(float(c[m,n].real)) for n in range(N)] for m in ms]+[[arb(float(c[m,n].imag)) for n in range(N)] for m in ms])*X
    a=[[abs(arb(float(c[m,n].real)))+abs(arb(float(c[m,n].imag))) for n in range(N)] for m in ms]
    Lt=sum((a[m][n]*int(m)/2 for m in ms for n in range(N)),arb(0)); Lx=sum((a[m][n]*n for m in ms for n in range(N)),arb(0))
    e=Lt*pi/nt+Lx*th1/(2*(nx-1))+arb(1)/2**25; return g,arb(0,float(e.upper())*1.0000001)
(w1,e1),(w2,e2),(P2,_),(w4,e4),(P4,_)=field(C[0]),field(C[1]),field(C[1]*s),field(C[3]),field(C[3]*s)
m0=arb(mu)+arb(0,43*2.**-40+1e-15); ex=arb(0,float((th1/(2*(nx-1))).upper())*1.0000001); low,lowh,lowq,pt=9,9,9,-9
for t in range(nt):
    for x in range(nx):
        z=xi[x]+ex; a,b,B=w1[t,x]+e1,w2[t,x]+e2,-(P2[t,x]+e2); q=m0+z*(a-b-B)/2; h=(m0-z*B)*(m0-z*b)/q**2; g=z**2*(-(P4[t,x]+e4))*(w4[t,x]+e4)/q**2; v=1-h+g/3
        assert q>0; low=min(low,float(v.lower())); lowq=min(lowq,float(q.lower()))
        if x==0: lowh=min(lowh,float(h.lower()))
        if t==0: pt=max(pt,float(v.lower()))
print('w = -2 r^2 Psi_2 on 0.3<=xi<=1, all tau: w >= %.4f'%low); print('on C: 1-2m/r >= %.4f ; q >= %.4f'%(lowh,lowq)); print('slice tau=0: a cell with w >= %.4f'%pt)
