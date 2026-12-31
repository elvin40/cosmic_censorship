"""One cone for several solutions: K(x0; m,M,lo,hi)={ mJt<=t<=MJt (x>=x0), lo*Jt(x0)<=t<=hi*Jt(x0) (x<x0) }, t=delta theta, J=ball average. m,M,lo,hi FIXED for all solutions; only phase and x0 are scanned.
Full test: every constraint of the image under (sg S)^k by one linear program. usage: NAME M NE K EPS phases x0list m:M:lo:hi kmax"""
import sys,os; D0=os.path.dirname(os.path.abspath(__file__)); A_=sys.argv[:]; sys.argv=A_[:6]+['0','0']; __file__=D0+'/corecone.py'; exec(open(D0+'/corecone.py').read().split("def rows")[0])
phs=[float(q) for q in A_[6].split(',')]; X0=[float(q) for q in A_[7].split(',')]; m_,M_,lo,hi=map(float,A_[8].split(':')); kmax=int(A_[9]); one=s.mean@T@Pin
def rows(Y,x0):
    t=(T@Y)[ix]/X[:,None]; j=(J@T@Y)[ix]/X[:,None]; e=(s.o.ev(np.array([x0]))@J@T@Y)[0]; o=X>=x0; y=t[~o]*X[~o][:,None]; return np.vstack([t[o]-m_*j[o],M_*j[o]-t[o],hi*e-y,y-lo*e])
def LP(f,A): r=linprog(f,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(-1e6,1e6),method='highs'); return r.fun if r.status==0 else np.nan
for p in phs:
    i=int(round(p*n)); Q=np.eye(nx)
    for j in range(n): Q=E[(i+j)%n]@Q
    Q=sg*Q/abs(w[0])
    for x0 in X0:
        A=rows(Pin,x0); out=[]
        for kp in range(1,kmax+1):
            Qk=np.linalg.matrix_power(Q,kp); g=LP(s.mean@T@Qk@Pin,A)
            if not g>0: out.append('k=%d gain %.3g'%(kp,g)); continue
            v=np.array([LP(f/abs(f).max(),A) for f in rows(Qk@Pin,x0)]); out.append('k=%d gain %.3g rate>=%.3f %s (violated %d of %d, unsolved %d)'%(kp,g,(kp*np.log(abs(w[0]))+np.log(g))/(kp*H),'INVARIANT' if (v>0).all() else 'no',(v<=0).sum(),len(v),np.isnan(v).sum()))
        print('  phase %.3f a_C %.3f x0 %g: '%(p,s.a[i%n],x0)+' | '.join(out),flush=True)
