"""Certificate in ball arithmetic (Arb) for INTERIOR_PROOF_V3.md: (a) j > 2/25 for 0<=xi<=1, all tau (Theorem 1); (b) w = -2 r^2 Psi_2 > 3/100 for 3/10<=xi<=1, all tau (Prop. 5.1); (c) 1-2m/r > 14/25 on C.
Integer mantissas of RT's file RefA.dat go to Arb exactly; no float enters a bound. RT error: 2^-24 for each field in the sum norm and for mu (their combined bound). Each threshold is compared as an Arb inequality.
The script stops if the file hash or the layout is not the expected one, and if Python runs without assertions.
Run: ../rigor/.venv/bin/python certificate.py [RefA.dat]"""
import os,sys,re,hashlib
sys.dont_write_bytecode=True
import flint
from flint import arb,arb_mat
flint.ctx.prec=120
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../rigor/ref/RefA.dat')
raw=open(f,'rb').read(); s=raw.decode(); print('sha256',hashlib.sha256(raw).hexdigest())
if not __debug__: raise SystemExit('run without -O')
assert hashlib.sha256(raw).hexdigest()=='5776e6038f994e06b4b82fc638d797154f630aeee37b251058512d3cb4cd450b'   # anc/sourcecode/RefA.dat of arXiv:1203.3766
two=arb(2); g=lambda p,k:int(re.search(k+r' (-?\d+)',p).group(1))
mu=arb(g(s,'coeff'))*two**g(s,'TwoExp'); F=[]
for p in s.split('\nField\n')[1:]:
    M,N,e=g(p,'num_m'),g(p,'num_n'),g(p,'TwoExp'); z=[(int(a),int(b)) for a,b in re.findall(r'\((-?\d+),(-?\d+)\)',p)]; assert len(z)==M*N and g(p,'off_m')==0==g(p,'off_n')
    F.append([[(z[m*N+n][0],z[m*N+n][1],e) for n in range(N)] for m in range(M)])
print('largest mantissa has',max(abs(c).bit_length() for h in F for r in h for q in r for c in q[:2]),'bits (more than 53: conversion to double is not exact)')
assert len(F)==4 and all(len(h)==len(F[0]) and len(r)==len(F[0][0]) for h in F for r in h); assert abs(mu-arb('0.168307078963449969510134979'))<two**-24   # four fields, one layout, mu of RT
W=lambda k:1 if k==0 else 2
pi=arb.pi(); E=two**-24; u=arb(0,1); mu=mu+u*E
def coef(i,sign): return [[tuple(arb(q)*two**h[2]*W(m)*W(n)*(sign**n) for q in h[:2]) for n,h in enumerate(r)] for m,r in enumerate(F[i])]   # +1: f ; -1: P f, since cos(n(pi-theta))=(-1)^n cos(n theta)
def table(c,ths,k=1):                                         # sum c_mn e^{im tau/2} cos(n theta), real part, on cells; k = number of fields in c
    M,N=len(c),len(c[0]); B=arb_mat([[c[m][n][0] for n in range(N)] for m in range(M)]+[[c[m][n][1] for n in range(N)] for m in range(M)])
    T=arb_mat([[(pi*(m*t)/nt).cos() for m in range(M)]+[-(pi*(m*t)/nt).sin() for m in range(M)] for t in range(nt)])
    X=arb_mat([[(x*n).cos() for x in ths] for n in range(N)]); a=[[abs(q[0])+abs(q[1]) for q in r] for r in c]
    Lt=sum((a[m][n]*m/2 for m in range(M) for n in range(N)),arb(0)); Lx=sum((a[m][n]*n for m in range(M) for n in range(N)),arb(0))
    r=Lt*pi/nt+Lx*(ths[1]-ths[0])/2+k*E; return T*B*X,u*r     # |tau-tau_t|<=pi/nt, |theta-theta_x|<=step/2, exact solution
def run(nt_,nx,xmin):
    global nt; nt=nt_; th1=xmin.acos(); return [th1*x/(nx-1) for x in range(nx)]
# (a)
ths=run(301,2401,arb(0)); c=[coef(1,1),coef(1,-1),coef(2,1),coef(2,-1)]; D=[[tuple(c[0][m][n][q]-c[1][m][n][q]-c[2][m][n][q]+c[3][m][n][q] for q in (0,1)) for n in range(len(c[0][0]))] for m in range(len(c[0]))]
G,e=table(D,ths,4); d=u*((ths[1]-ths[0])/2); xi=[x.cos()+d for x in ths]; lo=None
for t in range(nt):
    for x in range(len(ths)):
        j=1-xi[x]*(G[t,x]+e)/(2*mu); assert j>arb(2)/25; lo=j.lower() if lo is None or j.lower()<lo else lo
print('(a) j > 2/25 on all cells; smallest lower end',lo.str(6))
# (b),(c)
ths=run(241,601,arb(3)/10); T=lambda i,q:table(coef(i,q),ths); (w1,e1),(w2,e2),(q2,_),(w4,e4),(q4,_)=T(0,1),T(1,1),T(1,-1),T(3,1),T(3,-1); d=u*((ths[1]-ths[0])/2); xi=[x.cos()+d for x in ths]; lo=lh=None
for t in range(nt):
    for x in range(len(ths)):
        z=xi[x]; a,b,B=w1[t,x]+e1,w2[t,x]+e2,-(q2[t,x]+e2); q=mu+z*(a-b-B)/2; h=(mu-z*B)*(mu-z*b)/q**2; w=1-h+z**2*(-(q4[t,x]+e4))*(w4[t,x]+e4)/q**2/3
        assert q>0 and w>arb(3)/100; lo=w.lower() if lo is None or w.lower()<lo else lo
        if x==0: assert h>arb(14)/25; lh=h.lower() if lh is None or h.lower()<lh else lh
print('(b) w > 3/100 on all cells; smallest lower end',lo.str(6)); print('(c) 1-2m/r > 14/25 on C; smallest lower end',lh.str(6)); print('ALL INEQUALITIES CERTIFIED')
