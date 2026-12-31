"""corescan with one more constant: core bound -c1*J tau(x0) <= tau <= c2*J tau(x0) for x<x0, c1 and c2 separately, and optionally a second core shell [x0/2,x0] with own bounds.
usage: NAME M NE K EPS nphase shells(1|2) [x0 list]"""
import sys,os; D0=os.path.dirname(os.path.abspath(__file__)); A_=sys.argv[:]; sys.argv=A_[:6]+['0','0']; __file__=D0+'/corecone.py'; exec(open(D0+'/corecone.py').read().split("def rows")[0]); nph,sh=int(A_[6]),int(A_[7])
def fields(Y): return (T@Y)[ix]/X[:,None],(J@T@Y)[ix]/X[:,None]
tP,jP=fields(Pin); one=(s.mean@T@Pin); res=[]
def sets(x0): return [X<x0] if sh==1 else [X<x0/2,(X>=x0/2)&(X<x0)]
def rows(Y,x0,c):
    t,j=fields(Y); e=(s.o.ev(np.array([x0]))@J@T@Y)[0]; o=X>=x0; R=[t[o]-c['m']*j[o],c['M']*j[o]-t[o]]
    for i,(lo,hi) in zip(sets(x0),c['core']): y=t[i]*X[i][:,None]; R+=[hi*e-y,y-lo*e]
    return np.vstack(R)
def LP(f,A,cap=1e6): r=linprog(f,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=one[None],b_eq=[1.],bounds=(-cap,cap),method='highs'); return r.fun if r.status==0 else np.nan
def loose(c,q): return dict(m=c['m']-q*.5,M=c['M']+q*3,core=[(lo-q*(abs(lo)+abs(hi)),hi+q*(abs(lo)+abs(hi))) for lo,hi in c['core']])
for i in np.linspace(0,n,nph+1).astype(int)[:-1]:
    Q=np.eye(nx)
    for j in range(n): Q=E[(i+j)%n]@Q
    Q=sg*Q/abs(w[0]); wq,vq=np.linalg.eig(Q); r=T@vq[:,abs(wq).argmax()].real; r*=np.sign(s.mean@r); t_=r[ix]; j_=(J@r)[ix]
    for x0 in ([float(q) for q in A_[8].split(",")] if len(A_)>8 else (.02,.05,.1,.2,.3,.45,.6,.8)):
        e=(s.o.ev(np.array([x0]))@J@r)[0]; o=X>=x0
        if not(e>0 and j_[o].min()>0 and (t_/j_)[o].min()>-1): continue
        c=dict(m=(t_/j_)[o].min(),M=(t_/j_)[o].max(),core=[((t_[q]/e).min(),(t_[q]/e).max()) if q.any() else (0,0) for q in sets(x0)]); g=LP(s.mean@T@Q@Pin,rows(Pin,x0,loose(c,.02))); res.append((g if g==g else -np.inf,i/n,x0,c,Q))
res.sort(key=lambda q:-q[0]); print('  shells %d: cones that contain R: %d; with positive gain: %d'%(sh,len(res),sum(q[0]>0 for q in res)))
for g,p,x0,c,Q in res[:3]:
    print('  best: phase %.3f a_C %.2f x0 %g m_R %.2f M_R %.2f core %s gain %.4g'%(p,s.a[int(round(p*n))%n],x0,c['m'],c['M'],[(round(float(a),2),round(float(b),2)) for a,b in c['core']],g),end='')
    if g>0:
        for q in (.02,.05,.1):
            A=rows(Pin,x0,loose(c,q))
            for kp in (1,2):
                Qk=np.linalg.matrix_power(Q,kp); gg=LP(s.mean@T@Qk@Pin,A); 
                if not gg>0: print(' | loosened %g k=%d gain %.3g'%(q,kp,gg),end=''); continue
                v=[LP(f/abs(f).max(),A) for f in rows(Qk@Pin,x0,loose(c,q))]; print(' | loosened %g k=%d gain %.3g (rate>=%.3f) %s: violated %d of %d, unsolved %d'%(q,kp,gg,(kp*np.log(abs(w[0]))+np.log(gg))/(kp*H),'INVARIANT' if np.nanmin(v)>0 and not np.isnan(v).any() else 'no',(np.array(v)<=0).sum(),len(v),np.isnan(v).sum()),end='',flush=True)
    print(flush=True)
